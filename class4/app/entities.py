from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db import Entity


class Account(Entity):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    login = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    registered_at = Column(DateTime, default=datetime.utcnow)

    solutions = relationship("Solution", back_populates="account")


class Course(Entity):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    summary = Column(Text, default="")
    owner_id = Column(Integer, ForeignKey("accounts.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    exercises = relationship("Exercise", back_populates="course",
                             cascade="all, delete-orphan")


class Exercise(Entity):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    heading = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    level = Column(String, default="easy")
    created_at = Column(DateTime, default=datetime.utcnow)

    course = relationship("Course", back_populates="exercises")
    solutions = relationship("Solution", back_populates="exercise",
                             cascade="all, delete-orphan")


class Solution(Entity):
    __tablename__ = "solutions"

    id = Column(Integer, primary_key=True, index=True)
    exercise_id = Column(Integer, ForeignKey("exercises.id"), nullable=False)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    submitted_text = Column(Text, nullable=False)
    verdict = Column(Text, nullable=True)
    feedback = Column(Text, nullable=True)
    passed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    exercise = relationship("Exercise", back_populates="solutions")
    account = relationship("Account", back_populates="solutions")