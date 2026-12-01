"""Gestire l'errore: IntegrityError e l'eccezione del driver che sta dentro (e.orig)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url
from sqlalchemy.exc import IntegrityError

engine = create_engine(
    make_url(),
    connect_args={"options": "-c search_path=cineteca,public"},
)

INSERT = text("INSERT INTO rooms (code, name, seats) VALUES (:code, :name, :seats)")

attempts = [
    {"code": "S10", "name": "Sala Moretti", "seats": 0},
    {"code": "S1", "name": "Sala Fellini bis", "seats": 80},
]

for room in attempts:
    try:
        with engine.begin() as conn:
            conn.execute(INSERT, room)
    except IntegrityError as error:
        print("sala", room["code"], "rifiutata")
        print("  eccezione del driver:", type(error.orig).__name__)
        print("  constraint violato:", error.orig.diag.constraint_name)
        print("  messaggio:", str(error.orig).splitlines()[0])
    else:
        print("sala", room["code"], "inserita")

with engine.connect() as conn:
    print("sale in tabella:", conn.execute(text("SELECT count(*) FROM rooms")).scalar())
