from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db import session_scope
from app.entities import Exercise, Course
from app.contracts import ExerciseIn, ExercisePatch, ExerciseView

router = APIRouter(prefix="/api/exercises", tags=["exercises"])


def _load_exercise(db: Session, exercise_id: int) -> Exercise:
    item = db.get(Exercise, exercise_id)
    if item is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Задание не найдено")
    return item


@router.post("", response_model=ExerciseView, status_code=status.HTTP_201_CREATED)
def add_exercise(payload: ExerciseIn, db: Session = Depends(session_scope)):
    parent = db.get(Course, payload.course_id)
    if parent is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Курс не найден")

    item = Exercise(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("", response_model=list[ExerciseView])
def list_exercises(course_id: int | None = None, db: Session = Depends(session_scope)):
    query = db.query(Exercise)
    if course_id is not None:
        query = query.filter(Exercise.course_id == course_id)
    return query.all()


@router.get("/{exercise_id}", response_model=ExerciseView)
def single_exercise(exercise_id: int, db: Session = Depends(session_scope)):
    return _load_exercise(db, exercise_id)


@router.patch("/{exercise_id}", response_model=ExerciseView)
def edit_exercise(exercise_id: int, payload: ExercisePatch, db: Session = Depends(session_scope)):
    item = _load_exercise(db, exercise_id)
    for field, val in payload.model_dump(exclude_unset=True).items():
        setattr(item, field, val)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{exercise_id}", status_code=status.HTTP_204_NO_CONTENT)
def drop_exercise(exercise_id: int, db: Session = Depends(session_scope)):
    item = _load_exercise(db, exercise_id)
    db.delete(item)
    db.commit()