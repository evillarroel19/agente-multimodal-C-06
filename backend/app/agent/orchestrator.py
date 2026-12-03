
import json

from app.tools.expense_tools import consultar_solicitud_gasto
from app.services.analysis_service import analyze_evidence_mock
from app.database.models import ExpenseAnalysis


def ejecutar_analisis(expense_id: int, db):
    # 1. Consultar información oficial
    result = consultar_solicitud_gasto(
        expense_id=expense_id,
        db=db
    )

    if not result["success"]:
        return result

    expense = result["expense"]
    policy = result["policy"]

    # 2. Ejecutar el análisis
    analysis = analyze_evidence_mock(
        expense=expense,
        policy=policy
    )

    # 3. Guardar el resultado
    record = ExpenseAnalysis(
        expense_id=expense_id,
        receipt_data=analysis.receipt.model_dump_json(),
        audio_transcription=analysis.audio_transcription,
        findings=json.dumps(
            analysis.inconsistencies,
            ensure_ascii=False
        ),
        recommendation=analysis.recommendation,
        confidence=analysis.confidence,
        analysis_mode="mock",
        status="completed"
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    # 4. Devolver un resultado estructurado
    return {
        "success": True,
        "analysis_id": record.id,
        "expense_id": expense_id,
        "analysis_mode": record.analysis_mode,
        "receipt": analysis.receipt.model_dump(),
        "audio_transcription": analysis.audio_transcription,
        "inconsistencies": analysis.inconsistencies,
        "missing_information": analysis.missing_information,
        "recommendation": analysis.recommendation,
        "explanation": analysis.explanation,
        "confidence": analysis.confidence
    }
