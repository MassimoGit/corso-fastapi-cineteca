"""Il commit dimenticato: nessun errore, ma la sala non c'è."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(
    make_url(),
    connect_args={"options": "-c search_path=cineteca,public"},
)

with engine.connect() as conn:
    conn.execute(text("INSERT INTO rooms (code, name, seats) VALUES ('S11', 'Sala dimenticata', 30)"))
    print("dentro il blocco:", conn.execute(text("SELECT count(*) FROM rooms WHERE code = 'S11'")).scalar())

with engine.connect() as conn:
    print("dopo il blocco:", conn.execute(text("SELECT count(*) FROM rooms WHERE code = 'S11'")).scalar())
