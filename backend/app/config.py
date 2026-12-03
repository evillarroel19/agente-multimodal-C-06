
import os

# Identificación del caso
CASO_ID = "C-06"
SEMILLA = 6529

# Configuración de la aplicación
APP_NAME = "FinGuard AI"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = (
    "Plataforma inteligente para revisar solicitudes "
    "de reembolso de gastos empresariales."
)

# Configuración de Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "")

# Configuración del frontend
FRONTEND_URL = "http://localhost:5173"
