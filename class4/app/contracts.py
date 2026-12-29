from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, ConfigDict


# ---------- Account ----------
class AccountIn(BaseModel):
    login: str
    email: EmailStr
    password: str


class AccountAuth(BaseModel):
    login: str
    password: str


class AccountView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    login: str
    email: str
    registered_at: datetime


# ---------- Course ----------
class CourseIn(BaseModel):
    name: str
    summary: Optional[str] = ""
    owner_id: Optional[int] = None


class CoursePatch(BaseModel):
    name: Optional[str] = None
    summary: Optional[str] = None


class CourseView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    summary: Optional[str]
    owner_id: Optional[int]
    created_at: datetime


# ---------- Exercise ----------
class ExerciseIn(BaseModel):
    course_id: int
    heading: str
    body: str
    level: Optional[str] = "easy"


class ExercisePatch(BaseModel):
    heading: Optional[str] = None
    body: Optional[str] = None
    level: Optional[str] = None


class ExerciseView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    course_id: int
    heading: str
    body: str
    level: Optional[str]
    created_at: datetime


# ---------- Solution ----------
class SolutionIn(BaseModel):
    exercise_id: int
    account_id: int
    submitted_text: str


class SolutionView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    exercise_id: int
    account_id: int
    submitted_text: str
    verdict: Optional[str]
    feedback: Optional[str]
    passed: bool
    created_at: datetime