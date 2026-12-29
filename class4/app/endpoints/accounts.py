import hashlib
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db import session_scope
from app.entities import Account
from app.contracts import AccountIn, AccountAuth, AccountView

router = APIRouter(prefix="/api/accounts", tags=["accounts"])


def _digest(raw: str) -> str:
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


@router.post("", response_model=AccountView, status_code=status.HTTP_201_CREATED)
def register(payload: AccountIn, db: Session = Depends(session_scope)):
    clash = db.query(Account).filter(
        (Account.login == payload.login) | (Account.email == payload.email)
    ).first()
    if clash:
        raise HTTPException(status.HTTP_409_CONFLICT, "Логин или email заняты")

    record = Account(
        login=payload.login,
        email=payload.email,
        password_hash=_digest(payload.password),
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.post("/signin")
def signin(payload: AccountAuth, db: Session = Depends(session_scope)):
    record = db.query(Account).filter(Account.login == payload.login).first()
    if not record or record.password_hash != _digest(payload.password):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Неверные данные")

    return {"status": "ok", "account_id": record.id}


@router.get("", response_model=list[AccountView])
def all_accounts(db: Session = Depends(session_scope)):
    return db.query(Account).all()