
import mimetypes
from pathlib import Path

from google import genai
from google.genai import types

from app.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL
)

from app.database.connection import DATA_DIR
from app.agent.schemas import EvidenceAnalysis
from app.agent.instructions import SYSTEM_INSTRUCTIONS


IMAGE_MIMES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
}

AUDIO_MIMES = {
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".ogg": "audio/ogg",
    ".webm": "audio/webm",
    ".m4a": "audio/mp4",
}


def get_evidence_path(relative_path: str) -> Path:
    path = (DATA_DIR.parent / relative_path).resolve()
    base = DATA_DIR.resolve()

    if not path.is_relative_to(base):
        raise ValueError("Ruta de evidencia no permitida.")

    if not path.is_file():
        raise FileNotFoundError(
            f"No se encontró la evidencia: {relative_path}"
        )

    return path


def analyze_evidence_gemini(
    expense: dict,
    policy: dict
) -> EvidenceAnalysis:

    if not GEMINI_API_KEY:
        raise RuntimeError(
            "No se configuró GEMINI_API_KEY en backend/.env"
        )

    client = genai.Client(api_key=GEMINI_API_KEY)

    contents = []

    prompt = f"""
Analiza la solicitud de reembolso utilizando las evidencias adjuntas.

DATOS OFICIALES DEL SISTEMA:

Empleado: {expense["employee_name"]}
Categoría: {expense["category"]}
Importe declarado: {expense["declared_amount"]}
Descripción: {expense["description"]}

POLÍTICA EMPRESARIAL:

Categoría: {policy["category"]}
Importe máximo: {policy["maximum_amount"]}
Requiere recibo: {policy["requires_receipt"]}

TAREAS:

1. Extrae los datos del recibo.
2. Interpreta la explicación del audio, si existe.
3. Compara el recibo con el importe declarado.
4. Compara el gasto con la política empresarial.
5. Identifica contradicciones y datos faltantes.
6. Genera una recomendación justificada.

No inventes información.
Si una evidencia no está disponible, utiliza null.
No concluyas que existe fraude solo por una diferencia.
La recomendación no representa una aprobación definitiva.
"""

    contents.append(
        types.Part.from_text(text=prompt)
    )

    # Adjuntar imagen del recibo
    if expense.get("receipt_path"):
        image_path = get_evidence_path(
            expense["receipt_path"]
        )

        image_mime = IMAGE_MIMES.get(
            image_path.suffix.lower()
        )

        if not image_mime:
            raise ValueError("Formato de imagen no soportado.")

        contents.append(
            types.Part.from_bytes(
                data=image_path.read_bytes(),
                mime_type=image_mime
            )
        )

    # Adjuntar audio del empleado
    if expense.get("audio_path"):
        audio_path = get_evidence_path(
            expense["audio_path"]
        )

        audio_mime = AUDIO_MIMES.get(
            audio_path.suffix.lower()
        )

        if not audio_mime:
            raise ValueError("Formato de audio no soportado.")

        contents.append(
            types.Part.from_bytes(
                data=audio_path.read_bytes(),
                mime_type=audio_mime
            )
        )

    if not expense.get("receipt_path") and not expense.get("audio_path"):
        raise ValueError(
            "La solicitud no tiene evidencias adjuntas."
        )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTIONS,
            response_mime_type="application/json",
            response_schema=EvidenceAnalysis,
            temperature=0.1
        )
    )

    if not response.text:
        raise RuntimeError(
            "Gemini no devolvió una respuesta de texto."
        )

    return EvidenceAnalysis.model_validate_json(
        response.text
    )
