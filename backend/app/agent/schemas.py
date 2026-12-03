
from typing import Literal
from pydantic import BaseModel, Field


class ReceiptData(BaseModel):
    merchant: str | None = None
    date: str | None = None
    amount: float | None = None
    currency: str | None = None
    items: list[str] = Field(default_factory=list)


class EvidenceAnalysis(BaseModel):
    receipt: ReceiptData
    audio_transcription: str | None = None

    inconsistencies: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)

    recommendation: Literal[
        "approve",
        "request_information",
        "investigate",
        "reject"
    ]

    explanation: str
    confidence: float = Field(ge=0, le=1)
