
from app.database.models import Expense, ExpenseAnalysis, Incident


def proponer_incidencia(
    db,
    expense_id: int
):
    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not expense:
        return {
            "success": False,
            "error": "EXPENSE_NOT_FOUND"
        }

    analysis = (
        db.query(ExpenseAnalysis)
        .filter(ExpenseAnalysis.expense_id == expense_id)
        .order_by(ExpenseAnalysis.created_at.desc())
        .first()
    )

    if not analysis:
        return {
            "success": False,
            "error": "ANALYSIS_NOT_FOUND"
        }

    if analysis.recommendation != "investigate":
        return {
            "success": False,
            "error": "INVESTIGATION_NOT_RECOMMENDED",
            "recommendation": analysis.recommendation
        }

    findings = analysis.findings

    incident = Incident(
        expense_id=expense_id,
        reason=findings,
        severity="medium",
        status="pending_approval"
    )

    db.add(incident)
    db.commit()
    db.refresh(incident)

    return {
        "success": True,
        "incident_id": incident.id,
        "status": incident.status,
        "message": "Incidencia pendiente de aprobación humana."
    }


def decidir_incidencia(
    db,
    incident_id: int,
    decision: str
):
    if decision not in {"approved", "rejected"}:
        return {
            "success": False,
            "error": "INVALID_DECISION"
        }

    incident = db.query(Incident).filter(
        Incident.id == incident_id
    ).first()

    if not incident:
        return {
            "success": False,
            "error": "INCIDENT_NOT_FOUND"
        }

    if incident.status != "pending_approval":
        return {
            "success": False,
            "error": "ALREADY_DECIDED",
            "current_status": incident.status
        }

    incident.status = decision

    db.commit()
    db.refresh(incident)

    return {
        "success": True,
        "incident_id": incident.id,
        "status": incident.status
    }
