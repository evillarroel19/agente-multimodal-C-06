
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Ubicación de la carpeta backend
BASE_DIR = Path(__file__).resolve().parents[2]

# Crear carpeta data si todavía no existe
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Ubicación del archivo de base de datos
DATABASE_URL = f"sqlite:///{DATA_DIR / 'finguard.db'}"

# Crear motor de conexión
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# Crear sesiones para interactuar con la base de datos
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Clase base de nuestros modelos
Base = declarative_base()
