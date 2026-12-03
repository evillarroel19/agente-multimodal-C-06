
from app.agent.schemas import EvidenceAnalysis, ReceiptData


def analyze_evidence_mock(
    expense: dict,
    policy: dict
) -> EvidenceAnalysis:
    """
    Simulación del análisis multimodal.
    No utiliza Gemini ni interpreta archivos reales.
    """

    # Escenario de demostración para el gasto 3
    if expense["id"] == 3:
        receipt = ReceiptData(
            merchant="Comercializadora Demo",
            date="2026-12-01",
            amount=320.00,
            currency="PEN",
            items=[
                "Materiales de oficina",
                "Suministros para proyecto"
            ]
        )

        transcription = (
            "Compré materiales para el proyecto. "
            "El total que recuerdo haber pagado fue 350 soles."
        )

    else:
        receipt = ReceiptData()
        transcription = None

    inconsistencies = []
    missing_information = []

    declared_amount = expense["declared_amount"]

    if receipt.amount is not None:
        difference = round(
            declared_amount - receipt.amount,
            2
        )

        if difference != 0:
            inconsistencies.append(
                f"El empleado declaró S/{declared_amount:.2f}, "
                f"pero el recibo muestra S/{receipt.amount:.2f}. "
                f"La diferencia es S/{difference:.2f}."
            )

    else:
        missing_information.append(
            "No se pudo obtener el importe del recibo."
        )

    if receipt.amount is not None:
        if receipt.amount > policy["maximum_amount"]:
            inconsistencies.append(
                "El importe del recibo supera el límite "
                "establecido en la política empresarial."
            )

    if inconsistencies:
        recommendation = "investigate"
    elif missing_information:
        recommendation = "request_information"
    else:
        recommendation = "approve"

    return EvidenceAnalysis(
        receipt=receipt,
        audio_transcription=transcription,
        inconsistencies=inconsistencies,
        missing_information=missing_information,
        recommendation=recommendation,
        explanation=(
            "Resultado generado mediante el modo simulado. "
            "No se han procesado archivos reales."
        ),
        confidence=0.95
    )
