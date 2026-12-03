
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.database.models import Expense
from app.memory.memory_service import (
    guardar_mensaje,
    obtener_contexto
)

router = APIRouter(prefix="/memory", tags=["Memory"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class MessageRequest(BaseModel):
    role: Literal["user", "assistant", "manager"]
    message: str = Field(min_length=1, max_length=5000)


@router.post("/expenses/{expense_id}/messages")
def add_message(
    expense_id: int,
    payload: MessageRequest,
    db: Session = Depends(get_db)
):
    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not expense:
        raise HTTPException(404, "Expense not found")

    try:
        message = guardar_mensaje(
            db,
            expense_id,
            payload.role,
            payload.message
        )

        return {
            "success": True,
            "message_id": message.id,
            "expense_id": expense_id
        }

    except ValueError as error:
        raise HTTPException(400, str(error))


@router.get("/expenses/{expense_id}")
def get_memory(
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not expense:
        raise HTTPException(404, "Expense not found")

    return {
        "expense_id": expense_id,
        "history": obtener_contexto(db, expense_id)
    }
