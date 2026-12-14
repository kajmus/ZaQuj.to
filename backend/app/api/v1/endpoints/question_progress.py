from fastapi import APIRouter, Body, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import question_progress as progress_crud
from app.dependencies import DBSession, user_session_validate
from app.models.user import User
from app.schemas.question_progress import (
    QuestionProgressBulkUpdate,
    QuestionProgressUpdate,
)

question_progress_router = APIRouter(prefix="", tags=["question-progress"])


@question_progress_router.put(
    "/{question_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def save_question_progress(
    question_id: int,
    progress_data: QuestionProgressUpdate,
    db: AsyncSession = DBSession,
    current_user: User = Depends(user_session_validate),
) -> None:
    question_exists = await progress_crud.upsert_question_progress(
        db,
        current_user.id_user,
        question_id,
        progress_data.last_is_correct,
    )
    if not question_exists:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question {question_id} not found",
        )


@question_progress_router.patch(
    "",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def patch_question_progress(
    progress_updates: list[QuestionProgressBulkUpdate] = Body(min_length=1),
    db: AsyncSession = DBSession,
    current_user: User = Depends(user_session_validate),
) -> None:
    question_ids = [update.id_question for update in progress_updates]
    if len(question_ids) != len(set(question_ids)):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Each question may appear only once",
        )

    updated = await progress_crud.bulk_upsert_question_progress(
        db,
        current_user.id_user,
        [
            (update.id_question, update.last_is_correct)
            for update in progress_updates
        ],
    )
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="One or more questions were not found",
        )
