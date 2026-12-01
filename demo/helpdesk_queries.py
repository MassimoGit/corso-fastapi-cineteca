"""La prima query: i primi tre clienti dell'helpdesk, in ordine alfabetico."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url())

query = text("SELECT id_cliente, ragione_sociale, piano FROM clienti ORDER BY ragione_sociale LIMIT 3")

with engine.connect() as conn:
    result = conn.execute(query)
    for row in result:
        print(row)
