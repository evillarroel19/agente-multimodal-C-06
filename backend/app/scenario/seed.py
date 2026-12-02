
import random

from app.database.connection import Base, engine, SessionLocal
from app.database.models import Expense

CASO_ID = "C-06"
SEMILLA = 6529


def initialize_scenario():
    """Crea las tablas y carga el escenario inicial."""

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # Evita duplicar los registros al reiniciar el servidor
        if db.query(Expense).count() > 0:
            return

        rng = random.Random(SEMILLA)

        categories = [
            ("Transporte", 200),
            ("Alimentación", 150),
            ("Materiales", 500),
            ("Hospedaje", 700),
        ]

        employees = [
            "Ana Torres",
            "Carlos Mendoza",
            "Lucía Ramírez",
            "Diego Flores",
            "María Sánchez",
        ]

        for index, employee in enumerate(employees):
            category, base_limit = categories[index % len(categories)]

            # La semilla modifica los importes del escenario
            amount_declared = base_limit + rng.randint(20, 180)

            # La semilla también modifica la diferencia del comprobante
            discrepancy = rng.choice([0, 0, 15, 30, 50])
            receipt_amount = amount_declared - discrepancy

            # La semilla modifica la prioridad de cada solicitud
            priority = rng.choice(["low", "medium", "high"])

            expense = Expense(
                employee_name=employee,
                category=category,
                amount_declared=amount_declared,
                receipt_amount=receipt_amount,
                description=f"Solicitud de reembolso de {category.lower()}",
                status="pending",
                priority=priority,
            )

            db.add(expense)

        db.commit()

        print(f"[{CASO_ID}] Escenario creado con SEMILLA={SEMILLA}")

    finally:
        db.close()
