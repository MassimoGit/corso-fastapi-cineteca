"""Elenca le sale della cineteca."""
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
    for row in conn.execute(text("SELECT room_id, code, name, seats FROM rooms ORDER BY room_id")):
        print(row)
