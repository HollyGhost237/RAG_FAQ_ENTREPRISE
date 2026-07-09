from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# ERR-09 : validation explicite pour éviter un crash obscur avec create_engine(None)
if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL n'est pas défini dans l'environnement. "
        "Vérifiez votre fichier .env ou les variables d'environnement Docker."
    )

engine = create_engine(
    DATABASE_URL,
    echo=True
)


SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()