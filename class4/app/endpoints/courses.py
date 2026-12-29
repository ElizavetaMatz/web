from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db import session_scope
from app.entities import Course
from app.contracts import CourseIn, CoursePatch, CourseView

router = APIRouter(prefix="/api/courses", tags=["courses"])


def _find_or_404(db: Session, course_id: int) -> Course:
    course = db.get(Course, course_id)
    if course is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Курс не найден")
    return course


@router.post("", response_model=CourseView, status_code=status.HTTP_201_CREATED)
def add_course(payload: CourseIn, db: Session = Depends(session_scope)):
    course = Course(**payload.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.get("", response_model=list[CourseView])
def all_courses(db: Session = Depends(session_scope)):
    return db.query(Course).all()


@router.get("/{course_id}", response_model=CourseView)
def one_course(course_id: int, db: Session = Depends(session_scope)):
    return _find_or_404(db, course_id)


@router.patch("/{course_id}", response_model=CourseView)
def change_course(course_id: int, payload: CoursePatch, db: Session = Depends(session_scope)):
    course = _find_or_404(db, course_id)
    changes = payload.model_dump(exclude_unset=True)
    for field, val in changes.items():
        setattr(course, field, val)
    db.commit()
    db.refresh(course)
    return course


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_course(course_id: int, db: Session = Depends(session_scope)):
    course = _find_or_404(db, course_id)
    db.delete(course)
    db.commit()