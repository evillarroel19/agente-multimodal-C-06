
import os
from dotenv import load_dotenv

# Carga las variables de backend/.env
BACKEND_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

load_dotenv(os.path.join(BACKEND_DIR, ".env"))

CASO_ID = "C-06"
SEMILLA = 6529

APP_NAME = "FinGuard AI"
APP_VERSION = "1.0.0"

APP_DESCRIPTION = (
    "Plataforma inteligente para revisar solicitudes "
    "de reembolso de gastos empresariales."
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)

FRONTEND_URL = "http://localhost:5173"
