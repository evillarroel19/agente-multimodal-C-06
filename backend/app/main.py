
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router
from app.config import APP_NAME, APP_VERSION, APP_DESCRIPTION, FRONTEND_URL


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
)


# Permite que React se comunique con FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Registrar las rutas
app.include_router(health_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to FinGuard AI API",
        "documentation": "/docs",
    }
