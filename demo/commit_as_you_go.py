"""conn.commit(): la modifica diventa definitiva (lo stile "commit as you go")."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url(), echo=True)
SEATS = text("SELECT seats FROM cineteca.rooms WHERE code = 'S1'")

with engine.connect() as conn:
    conn.execute(text("UPDATE cineteca.rooms SET seats = 130 WHERE code = 'S1'"))
    conn.commit()
    print("dopo il commit, posti della sala S1:", conn.execute(SEATS).scalar())

with engine.connect() as conn:
    print("in una nuova connection, posti della sala S1:", conn.execute(SEATS).scalar())

    # Rimettiamo i posti com'erano, con un altro commit.
    conn.execute(text("UPDATE cineteca.rooms SET seats = 120 WHERE code = 'S1'"))
    conn.commit()
