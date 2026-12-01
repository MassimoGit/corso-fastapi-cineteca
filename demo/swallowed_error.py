"""Un errore inghiottito dentro engine.begin(): la transaction resta abortita."""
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

with engine.begin() as conn:
    try:
        conn.execute(text("INSERT INTO rooms (code, name, seats) VALUES ('S1', 'Sala doppia', 10)"))
    except IntegrityError:
        print("codice già usato, vado avanti")
    conn.execute(text("SELECT count(*) FROM rooms"))
