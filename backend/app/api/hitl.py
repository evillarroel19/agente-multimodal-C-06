
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.database.models import Incident
from app.database.connection import SessionLocal
from app.hitl.hitl_service import (
    proponer_incidencia,
    decidir_incidencia
)

router = APIRouter(prefix="/hitl", tags=["Human Approval"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class DecisionRequest(BaseModel):
    decision: Literal["approved", "rejected"]


@router.post("/expenses/{expense_id}/propose")
def propose_incident(
    expense_id: int,
    db: Session = Depends(get_db)
):
    result = proponer_incidencia(db, expense_id)

    if not result["success"]:
        raise HTTPException(400, detail=result)

    return result


@router.post("/incidents/{incident_id}/decision")
def decide_incident(
    incident_id: int,
    payload: DecisionRequest,
    db: Session = Depends(get_db)
):
    result = decidir_incidencia(
        db,
        incident_id,
        payload.decision
    )

    if not result["success"]:
        status_code = (
            404 if result["error"] == "INCIDENT_NOT_FOUND"
            else 400
        )
        raise HTTPException(status_code=status_code, detail=result)

    return result

@router.get("/incidents/pending")
def get_pending_incidents(db: Session = Depends(get_db)):
    incidents = (
        db.query(Incident)
        .filter(Incident.status == "pending_approval")
        .order_by(Incident.created_at.desc())
        .all()
    )

    return [
        {
            "id": incident.id,
            "expense_id": incident.expense_id,
            "reason": incident.reason,
            "severity": incident.severity,
            "status": incident.status,
            "created_at": (
                incident.created_at.isoformat()
                if incident.created_at
                else None
            ),
        }
        for incident in incidents
    ]