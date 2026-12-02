
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Expense

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.get("/")
def get_expenses(db: Session = Depends(get_db)):
    """Devuelve todas las solicitudes de reembolso."""

    expenses = db.query(Expense).all()

    return [
        {
            "id": expense.id,
            "employee_name": expense.employee_name,
            "category": expense.category,
            "amount_declared": expense.amount_declared,
            "receipt_amount": expense.receipt_amount,
            "description": expense.description,
            "status": expense.status,
            "priority": expense.priority,
        }
        for expense in expenses
    ]


@router.get("/{expense_id}")
def get_expense(expense_id: int, db: Session = Depends(get_db)):
    """Devuelve una solicitud específica."""

    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "id": expense.id,
        "employee_name": expense.employee_name,
        "category": expense.category,
        "amount_declared": expense.amount_declared,
        "receipt_amount": expense.receipt_amount,
        "description": expense.description,
        "status": expense.status,
        "priority": expense.priority,
    }
