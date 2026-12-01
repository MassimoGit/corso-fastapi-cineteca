"""Un segnaposto senza il suo valore: la query non parte."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url())

query = text("SELECT id_ticket, oggetto FROM ticket WHERE id_cliente = :customer_id")

with engine.connect() as conn:
    rows = conn.execute(query).all()
