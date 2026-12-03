
from io import BytesIO
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from PIL import Image
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal, DATA_DIR
from app.database.models import Expense

router = APIRouter(prefix="/expenses", tags=["Evidence"])

EVIDENCE_DIR = DATA_DIR / "evidence"
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

ALLOWED_AUDIO_TYPES = {
    "audio/mpeg": ".mp3",
    "audio/mp3": ".mp3",
    "audio/wav": ".wav",
    "audio/x-wav": ".wav",
    "audio/ogg": ".ogg",
    "audio/webm": ".webm",
    "audio/mp4": ".m4a",
}


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def read_limited_file(file: UploadFile) -> bytes:
    content = await file.read(MAX_FILE_SIZE + 1)

    if not content:
        raise HTTPException(400, "El archivo está vacío.")

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(413, "El archivo supera el límite de 10 MB.")

    return content


@router.post("/{expense_id}/evidence")
async def upload_evidence(
    expense_id: int,
    receipt: UploadFile | None = File(default=None),
    audio: UploadFile | None = File(default=None),
    db: Session = Depends(get_db),
):
    if receipt is None and audio is None:
        raise HTTPException(
            400,
            "Debes adjuntar al menos una imagen o un audio."
        )

    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if expense is None:
        raise HTTPException(404, "La solicitud de gasto no existe.")

    files_to_save = []

    # Validar imagen del recibo
    if receipt is not None:
        image_content = await read_limited_file(receipt)

        try:
            image = Image.open(BytesIO(image_content))
            image.verify()

            if image.format not in {"JPEG", "PNG", "WEBP"}:
                raise ValueError("Formato no permitido.")

        except Exception:
            raise HTTPException(
                400,
                "El recibo debe ser una imagen JPEG, PNG o WEBP válida."
            )

        extension = {
            "JPEG": ".jpg",
            "PNG": ".png",
            "WEBP": ".webp",
        }[image.format]

        files_to_save.append(
            ("receipt", image_content, extension)
        )

    # Validar audio
    if audio is not None:
        audio_content = await read_limited_file(audio)

        extension = ALLOWED_AUDIO_TYPES.get(audio.content_type)

        if extension is None:
            raise HTTPException(
                400,
                "Formato de audio no permitido."
            )

        files_to_save.append(
            ("audio", audio_content, extension)
        )

    saved_paths = {}

    try:
        for file_type, content, extension in files_to_save:
            filename = f"{uuid4().hex}{extension}"
            destination = EVIDENCE_DIR / filename

            destination.write_bytes(content)

            saved_paths[file_type] = str(
                Path("data") / "evidence" / filename
            )

        if "receipt" in saved_paths:
            expense.receipt_path = saved_paths["receipt"]

        if "audio" in saved_paths:
            expense.audio_path = saved_paths["audio"]

        db.commit()

    except Exception:
        db.rollback()

        for path in saved_paths.values():
            absolute_path = DATA_DIR.parent / path
            absolute_path.unlink(missing_ok=True)

        raise HTTPException(
            500,
            "No se pudieron guardar las evidencias."
        )

    return {
        "success": True,
        "expense_id": expense.id,
        "uploaded": list(saved_paths.keys()),
        "receipt_path": expense.receipt_path,
        "audio_path": expense.audio_path,
        "message": "Evidencias almacenadas correctamente."
    }
