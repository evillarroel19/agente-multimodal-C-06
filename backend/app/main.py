
from fastapi import FastAPI

from app.api.expenses import router as expenses_router
from app.scenario.seed import initialize_scenario

app = FastAPI(
    title="FinGuard AI",
    description="AI-powered expense reimbursement review platform",
    version="1.0.0"
)


@app.on_event("startup")
def startup_event():
    initialize_scenario()


@app.get("/")
def root():
    return {
        "application": "FinGuard AI",
        "case_id": "C-06",
        "seed": 6529,
        "message": "FinGuard AI API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


app.include_router(expenses_router)
