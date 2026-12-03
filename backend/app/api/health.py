
from fastapi import APIRouter
from app.config import GEMINI_API_KEY, GEMINI_MODEL
from app.config import (
    APP_NAME,
    APP_VERSION,
    CASO_ID,
    SEMILLA,
)

router = APIRouter(tags=["System"])


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": APP_NAME,
        "version": APP_VERSION,
        "case_id": CASO_ID,
        "seed": SEMILLA,
    }


@router.get("/info")
def application_info():
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "description": (
            "Sistema de revisión inteligente de reembolsos."
        ),
        "case_id": CASO_ID,
        "seed": SEMILLA,
        "ai_provider": "Google Gemini",
        "ai_configured": bool(GEMINI_API_KEY),
        "ai_model": GEMINI_MODEL,
    }
