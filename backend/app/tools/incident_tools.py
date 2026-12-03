
from sqlalchemy.orm import Session

from app.database.models import Expense, Incident


def crear_incidencia(
    expense_id: int,
    motivo: str,
    severidad: str,
    db: Session,
) -> dict:
    """
    Registra una incidencia financiera de manera persistente.

    Esta herramienta debe ejecutarse únicamente después
    de recibir la aprobación del gerente financiero.
    """

    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if expense is None:
        return {
            "success": False,
            "error": "EXPENSE_NOT_FOUND",
            "message": "No se puede crear una incidencia para una solicitud inexistente.",
        }

    if not motivo.strip():
        return {
            "success": False,
            "error": "INVALID_REASON",
            "message": "El motivo de la incidencia es obligatorio.",
        }

    if severidad not in {"low", "medium", "high"}:
        return {
            "success": False,
            "error": "INVALID_SEVERITY",
            "message": "La severidad debe ser low, medium o high.",
        }

    incident = Incident(
        expense_id=expense_id,
        reason=motivo,
        severity=severidad,
        status="approved",
    )

    try:
        db.add(incident)
        db.commit()
        db.refresh(incident)

        return {
            "success": True,
            "incident_id": incident.id,
            "expense_id": incident.expense_id,
            "status": incident.status,
            "message": "Incident created successfully.",
        }

    except Exception:
        db.rollback()
        return {
            "success": False,
            "error": "DATABASE_ERROR",
            "message": "No se pudo registrar la incidencia.",
        }
