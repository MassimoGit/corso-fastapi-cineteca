"""create_engine prepara tutto ma non si collega: nessuna rete, nessun errore."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine

from db_url import make_url

engine = create_engine(make_url())
print("engine creato:", engine)
print("driver in uso:", engine.dialect.driver)
