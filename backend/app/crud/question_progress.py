from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.abcd_question import ABCDQuestion
from app.models.question_progress import QuestionProgress


async def upsert_question_progress(
    db: AsyncSession,
    user_id: int,
    question_id: int,
    last_is_correct: bool,
) -> bool:
    question = await db.get(ABCDQuestion, question_id)
    if question is None:
        return False

    await db.commit()
    answered_at = datetime.now(timezone.utc).replace(tzinfo=None)
    result = await db.execute(
        select(QuestionProgress).where(
            QuestionProgress.id_user == user_id,
            QuestionProgress.id_question == question_id,
        )
    )
    progress = result.scalar_one_or_none()
    await db.commit()

    if progress is not None:
        progress.last_is_correct = last_is_correct
        progress.last_answered_at = answered_at
    else:
        progress = QuestionProgress(
            id_user=user_id,
            id_question=question_id,
            last_is_correct=last_is_correct,
            last_answered_at=answered_at,
        )
        #Preventing possible race condition in case the function gets called 2 times in short amount of time
        try:
            async with db.begin_nested():
                db.add(progress)
                await db.flush()
        except IntegrityError:
            result = await db.execute(
                select(QuestionProgress).where(
                    QuestionProgress.id_user == user_id,
                    QuestionProgress.id_question == question_id,
                )
            )
            progress = result.scalar_one_or_none()
            if progress is None:
                raise
            progress.last_is_correct = last_is_correct
            progress.last_answered_at = answered_at

    await db.commit()
    return True


async def bulk_upsert_question_progress(
    db: AsyncSession,
    user_id: int,
    updates: list[tuple[int, bool]],
) -> bool:
    question_ids = [question_id for question_id, _ in updates]
    questions_result = await db.execute(
        select(ABCDQuestion.id_pytanie).where(
            ABCDQuestion.id_pytanie.in_(question_ids)
        )
    )
    if set(questions_result.scalars().all()) != set(question_ids):
        return False

    answered_at = datetime.now(timezone.utc).replace(tzinfo=None)
    values = [
        {
            "id_user": user_id,
            "id_question": question_id,
            "last_is_correct": last_is_correct,
            "last_answered_at": answered_at,
        }
        for question_id, last_is_correct in updates
    ]
    insert_statement = sqlite_insert(QuestionProgress)
    statement = insert_statement.values(values)
    await db.execute(
        statement.on_conflict_do_update(
            index_elements=["id_user", "id_question"],
            set_={
                "last_is_correct": statement.excluded.last_is_correct,
                "last_answered_at": statement.excluded.last_answered_at,
            },
        )
    )
    await db.commit()
    return True
