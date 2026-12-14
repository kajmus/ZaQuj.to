from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import DBSession, user_session_validate
from app.models.abcd_question import ABCDQuestion
from app.models.result import Result
from app.models.test import Test
from app.models.user import User

trial_exam_router = APIRouter(prefix="/trial-exams", tags=["trial-exams"])


class TrialExamResponse(BaseModel):
    id_testu: int


class TrialExamAnswer(BaseModel):
    is_correct: bool


class TrialExamFlashcard(BaseModel):
    id: int
    front_text: str
    back_text: str


class TrialExamFlashcardList(BaseModel):
    items: list[TrialExamFlashcard]
    total: int


async def get_owned_attempt(
    db: AsyncSession, attempt_id: int, user_id: int
) -> Test:
    result = await db.execute(
        select(Test).where(Test.id_testu == attempt_id, Test.id_user == user_id)
    )
    attempt = result.scalar_one_or_none()
    if attempt is None or attempt.mode != "fiszki":
        raise HTTPException(status_code=404, detail="Trial exam not found")
    return attempt


@trial_exam_router.post("", response_model=TrialExamResponse, status_code=201)
async def create_trial_exam(
    db: AsyncSession = DBSession,
    current_user: User = Depends(user_session_validate),
) -> TrialExamResponse:
    attempt = Test(id_user=current_user.id_user, mode="fiszki")
    db.add(attempt)
    await db.commit()
    await db.refresh(attempt)
    return TrialExamResponse(id_testu=attempt.id_testu)


@trial_exam_router.put("/{attempt_id}/answers/{question_id}", status_code=204)
async def save_trial_exam_answer(
    attempt_id: int,
    question_id: int,
    answer: TrialExamAnswer,
    db: AsyncSession = DBSession,
    current_user: User = Depends(user_session_validate),
) -> None:
    attempt = await get_owned_attempt(db, attempt_id, current_user.id_user)
    if attempt.finished_at is not None:
        raise HTTPException(status_code=409, detail="Trial exam is already finished")
    question = await db.get(ABCDQuestion, question_id)
    if question is None:
        raise HTTPException(status_code=404, detail="Flashcard not found")

    result = await db.execute(
        select(Result).where(
            Result.id_testu == attempt_id,
            Result.id_pytanie == question_id,
        )
    )
    saved_answer = result.scalar_one_or_none()
    if saved_answer is None:
        saved_answer = Result(id_testu=attempt_id, id_pytanie=question_id)
        db.add(saved_answer)
    saved_answer.boolean_answer = answer.is_correct
    saved_answer.selected_answer = "correct" if answer.is_correct else "incorrect"
    saved_answer.answered_at = datetime.utcnow()
    await db.commit()


@trial_exam_router.post("/{attempt_id}/finish", status_code=204)
async def finish_trial_exam(
    attempt_id: int,
    db: AsyncSession = DBSession,
    current_user: User = Depends(user_session_validate),
) -> None:
    attempt = await get_owned_attempt(db, attempt_id, current_user.id_user)
    if attempt.finished_at is None:
        attempt.finished_at = datetime.utcnow()
        await db.commit()


@trial_exam_router.get(
    "/{attempt_id}/failed-flashcards", response_model=TrialExamFlashcardList
)
async def get_failed_trial_exam_flashcards(
    attempt_id: int,
    db: AsyncSession = DBSession,
    current_user: User = Depends(user_session_validate),
) -> TrialExamFlashcardList:
    attempt = await get_owned_attempt(db, attempt_id, current_user.id_user)
    if attempt.finished_at is None:
        raise HTTPException(status_code=409, detail="Trial exam is not finished")

    result = await db.execute(
        select(ABCDQuestion)
        .join(Result, Result.id_pytanie == ABCDQuestion.id_pytanie)
        .where(
            Result.id_testu == attempt_id,
            Result.boolean_answer.is_(False),
        )
    )
    questions = result.scalars().all()
    items = [
        TrialExamFlashcard(
            id=question.id_pytanie,
            front_text=question.text,
            back_text=question.correct_answer,
        )
        for question in questions
    ]
    return TrialExamFlashcardList(items=items, total=len(items))
