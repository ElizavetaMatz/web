from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db import session_scope
from app.entities import Solution, Exercise, Account
from app.contracts import SolutionIn, SolutionView

router = APIRouter(prefix="/api/solutions", tags=["solutions"])


def _evaluate(answer: str) -> tuple[bool, str, str]:
    """Заглушка вместо LLM-проверки: возвращает (passed, verdict, feedback)."""
    cleaned = answer.strip()
    if not cleaned:
        return False, "Rejected", "Ответ пустой — попробуйте ещё раз."
    return True, "Accepted", "Проверка выполнена без LLM (заглушка)."


@router.post("", response_model=SolutionView, status_code=status.HTTP_201_CREATED)
def submit_solution(payload: SolutionIn, db: Session = Depends(session_scope)):
    if db.get(Exercise, payload.exercise_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Задание не найдено")
    if db.get(Account, payload.account_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Пользователь не найден")

    passed, verdict, feedback = _evaluate(payload.submitted_text)

    record = Solution(
        exercise_id=payload.exercise_id,
        account_id=payload.account_id,
        submitted_text=payload.submitted_text,
        verdict=verdict,
        feedback=feedback,
        passed=passed,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("", response_model=list[SolutionView])
def list_solutions(
    exercise_id: int | None = None,
    account_id: int | None = None,
    db: Session = Depends(session_scope),
):
    query = db.query(Solution)
    if exercise_id is not None:
        query = query.filter(Solution.exercise_id == exercise_id)
    if account_id is not None:
        query = query.filter(Solution.account_id == account_id)
    return query.all()


@router.get("/{solution_id}", response_model=SolutionView)
def one_solution(solution_id: int, db: Session = Depends(session_scope)):
    record = db.get(Solution, solution_id)
    if record is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Решение не найдено")
    return record