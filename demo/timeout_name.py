"""Errore comune: catturare il TimeoutError di Python invece di quello di SQLAlchemy."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

from app.database import settings

engine = create_engine(settings.database_url, pool_size=1, max_overflow=0, pool_timeout=1)

with Session(engine) as first:
    first.execute(text("SELECT 1"))  # occupa l'unica connessione del pool
    try:
        with Session(engine) as second:
            second.execute(text("SELECT 1"))
    except TimeoutError:  # SBAGLIATO: è il TimeoutError di Python, manca l'import da sqlalchemy.exc
        print("pool esaurito, riprova più tardi")
