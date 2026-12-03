
from sqlalchemy.orm import Session

from app.database.models import Expense, ExpensePolicy


def consultar_solicitud_gasto(
    expense_id: int,
    db: Session,
) -> dict:
    """
    Consulta una solicitud y su política financiera.
    Es una herramienta de solo lectura.
    """

    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if expense is None:
        return {
            "success": False,
            "error": "EXPENSE_NOT_FOUND",
            "message": f"No existe la solicitud {expense_id}.",
        }

    policy = db.query(ExpensePolicy).filter(
        ExpensePolicy.category == expense.category
    ).first()

    if policy is None:
        return {
            "success": False,
            "error": "POLICY_NOT_FOUND",
            "message": (
                f"No existe una política para {expense.category}."
            ),
        }

    return {
        "success": True,
        "expense": {
            "id": expense.id,
            "employee_name": expense.employee_name,
            "category": expense.category,
            "declared_amount": expense.declared_amount,
            "description": expense.description,
            "status": expense.status,
            "receipt_path": expense.receipt_path,
            "audio_path": expense.audio_path,
        },
        "policy": {
            "category": policy.category,
            "maximum_amount": policy.maximum_amount,
            "requires_receipt": bool(policy.requires_receipt),
        },
    }
