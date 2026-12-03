
from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)

from app.database.connection import Base


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    declared_amount = Column(Float, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String(30), default="pending")
    receipt_path = Column(String(255), nullable=True)
    audio_path = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class ExpensePolicy(Base):
    __tablename__ = "expense_policies"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), unique=True, nullable=False)
    maximum_amount = Column(Float, nullable=False)
    requires_receipt = Column(Integer, default=1)
    description = Column(Text, nullable=True)


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    expense_id = Column(Integer, ForeignKey("expenses.id"))
    reason = Column(Text, nullable=False)
    severity = Column(String(30), default="medium")
    status = Column(String(30), default="pending_approval")
    created_at = Column(DateTime, default=datetime.utcnow)


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    expense_id = Column(Integer, ForeignKey("expenses.id"))
    role = Column(String(30), nullable=False)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class ExpenseAnalysis(Base):
    __tablename__ = "expense_analyses"

    id = Column(Integer, primary_key=True, index=True)

    expense_id = Column(
        Integer,
        ForeignKey("expenses.id"),
        nullable=False
    )

    receipt_data = Column(Text, nullable=True)
    audio_transcription = Column(Text, nullable=True)

    findings = Column(Text, nullable=False)
    recommendation = Column(String(50), nullable=False)
    confidence = Column(Float, nullable=True)

    analysis_mode = Column(String(30), default="mock")
    status = Column(String(30), default="completed")

    created_at = Column(DateTime, default=datetime.utcnow)
