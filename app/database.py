# app/database.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import settings

# DB ENGINE
engine = create_engine(
    settings.DB_URL,
    echo=True,
    future=True      # optional (2.0 스타일)
)

# SESSION
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    future=True
)

# BASE
Base = declarative_base()

# DEPENDENCY (FastAPI)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()