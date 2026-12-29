from fastapi import FastAPI
from app.db import engine, Entity
from app import entities  # регистрирует таблицы в метаданных

from app.endpoints import accounts, courses, tasks, solutions

Entity.metadata.create_all(bind=engine)

app = FastAPI(title="Course Platform API", version="1.0")

app.include_router(accounts.router)
app.include_router(courses.router)
app.include_router(tasks.router)
app.include_router(solutions.router)


@app.get("/")
def ping():
    return {"service": "up", "docs": "/docs"}