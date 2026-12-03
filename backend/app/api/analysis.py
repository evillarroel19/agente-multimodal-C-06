
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.agent.orchestrator import ejecutar_analisis

router = APIRouter(prefix="/analysis", tags=["Analysis"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/expenses/{expense_id}")
def analyze_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    try:
        result = ejecutar_analisis(
            expense_id=expense_id,
            db=db
        )

        if not result["success"]:
            raise HTTPException(
                status_code=404,
                detail=result["message"]
            )

        return result

    except HTTPException:
        raise

    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error durante el análisis: {str(error)}"
        )
