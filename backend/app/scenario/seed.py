
import random

from sqlalchemy.orm import Session

from app.config import CASO_ID, SEMILLA
from app.database.models import Expense, ExpensePolicy


def generate_scenario(db: Session):
    """
    Crea los datos iniciales de FinGuard AI.
    La misma semilla produce el mismo escenario.
    """

    # Evitamos duplicar datos si ejecutamos el script nuevamente
    if db.query(Expense).count() > 0:
        print("Scenario already exists.")
        return

    rng = random.Random(SEMILLA)

    print(f"Generating scenario {CASO_ID} with seed {SEMILLA}")

    # 1. Políticas financieras
    policies = [
        {
            "category": "transport",
            "maximum_amount": rng.randint(100, 150),
            "description": "Transporte relacionado con actividades laborales.",
        },
        {
            "category": "food",
            "maximum_amount": rng.randint(80, 120),
            "description": "Alimentación durante actividades laborales.",
        },
        {
            "category": "materials",
            "maximum_amount": rng.randint(300, 400),
            "description": "Compra de materiales necesarios para el trabajo.",
        },
    ]

    for policy_data in policies:
        db.add(ExpensePolicy(**policy_data))

    # 2. Solicitudes de reembolso
    expenses = [
        Expense(
            employee_name="Isaias Torres",
            category="transport",
            declared_amount=85,
            description="Taxi para reunión con cliente.",
            status="pending",
        ),
        Expense(
            employee_name="Luis Mendoza",
            category="food",
            declared_amount=120,
            description="Almuerzo durante visita a cliente.",
            status="pending",
        ),
        Expense(
            employee_name="Carla Rojas",
            category="materials",
            declared_amount=350,
            description="Compra de materiales para proyecto.",
            status="pending",
        ),
        Expense(
            employee_name="Ana Torres",
            category="food",
            declared_amount=95 + rng.randint(5, 25),
            description="Cena durante actividad laboral.",
            status="pending",
        ),
    ]

    for expense in expenses:
        db.add(expense)

    db.commit()

    print("Scenario generated successfully.")


if __name__ == "__main__":
    from app.database.connection import SessionLocal

    db = SessionLocal()

    try:
        generate_scenario(db)
    finally:
        db.close()
