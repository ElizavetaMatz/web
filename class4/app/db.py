from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DB_URL = "sqlite:///./storage.db"

engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionFactory = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Entity(DeclarativeBase):
    pass


def session_scope():
    session = SessionFactory()
    try:
        yield session
    finally:
        session.close()