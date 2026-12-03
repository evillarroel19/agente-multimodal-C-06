
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.database.models import Expense, ExpensePolicy

router = APIRouter(prefix="/expenses", tags=["Expenses"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_expenses(db: Session = Depends(get_db)):
    expenses = db.query(Expense).order_by(Expense.id).all()

    return [
        {
            "id": expense.id,
            "employee_name": expense.employee_name,
            "category": expense.category,
            "declared_amount": expense.declared_amount,
            "description": expense.description,
            "status": expense.status,
            "created_at": expense.created_at,
        }
        for expense in expenses
    ]


# Esta ruta debe estar antes de /{expense_id}
@router.get("/policies/all")
def get_policies(db: Session = Depends(get_db)):
    policies = db.query(ExpensePolicy).order_by(
        ExpensePolicy.id
    ).all()

    return [
        {
            "id": policy.id,
            "category": policy.category,
            "maximum_amount": policy.maximum_amount,
            "requires_receipt": bool(policy.requires_receipt),
            "description": policy.description,
        }
        for policy in policies
    ]


@router.get("/{expense_id}")
def get_expense(expense_id: int, db: Session = Depends(get_db)):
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
        "declared_amount": expense.declared_amount,
        "description": expense.description,
        "status": expense.status,
    }
