
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Ubicación del archivo de base de datos
DATABASE_URL = "sqlite:///./data/finguard.db"

# Motor que administra la conexión con SQLite
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Fábrica de sesiones para consultar y modificar datos
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Clase base para definir las tablas
Base = declarative_base()


def get_db():
    """Proporciona una sesión de base de datos a cada endpoint."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
