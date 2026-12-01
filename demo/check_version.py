"""Legge la tabella cineteca.alembic_version per vedere a quale revisione è marcato il database."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import text

from app.database import engine

with engine.connect() as conn:
    rows = conn.execute(text("SELECT version_num FROM cineteca.alembic_version")).scalars().all()
    print("alembic_version in cineteca:", rows)
