"""Tutto o niente: la seconda sala viola il CHECK, e nemmeno la prima resta."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(
    make_url(),
    connect_args={"options": "-c search_path=cineteca,public"},
)

new_rooms = [
    {"code": "S9", "name": "Sala De Sica", "seats": 50},
    {"code": "S10", "name": "Sala Moretti", "seats": 0},
]

with engine.begin() as conn:
    conn.execute(
        text("INSERT INTO rooms (code, name, seats) VALUES (:code, :name, :seats)"),
        new_rooms,
    )
