
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router
from app.config import APP_NAME, APP_VERSION, APP_DESCRIPTION, FRONTEND_URL
from app.api.expenses import router as expenses_router
from app.api.evidence import router as evidence_router
from app.api.analysis import router as analysis_router
from app.api.memory import router as memory_router
from app.api.hitl import router as hitl_router

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
)


# Permite que React se comunique con FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
    "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Registrar las rutas
app.include_router(health_router)
app.include_router(expenses_router)
app.include_router(evidence_router)
app.include_router(analysis_router)
app.include_router(memory_router)
app.include_router(hitl_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to FinGuard AI API",
        "documentation": "/docs",
    }
