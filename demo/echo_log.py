"""echo=True: il SQL che parte davvero verso il server."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url(), echo=True)

query = text("SELECT id_ticket, oggetto FROM ticket WHERE id_cliente = :customer_id ORDER BY id_ticket LIMIT 2")

with engine.connect() as conn:
    rows = conn.execute(query, {"customer_id": 3}).all()
    print(rows)
