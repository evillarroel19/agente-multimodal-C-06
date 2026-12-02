
from sqlalchemy import Column, Integer, String, Float
from app.database.connection import Base


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    amount_declared = Column(Float, nullable=False)
    receipt_amount = Column(Float, nullable=False)
    description = Column(String, nullable=False)
    status = Column(String, default="pending")
    priority = Column(String, default="medium")
