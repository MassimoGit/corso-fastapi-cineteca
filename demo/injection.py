"""SQL injection: la stessa ricerca per ragione sociale, scritta male e scritta bene."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, text

from db_url import make_url
from sqlalchemy.exc import ProgrammingError

engine = create_engine(make_url())

def search_wrong(conn, name):
    """SBAGLIATO: il testo scritto dall'utente finisce dentro la query."""
    query = f"SELECT ragione_sociale, piano FROM clienti WHERE ragione_sociale = '{name}'"
    return conn.execute(text(query)).all()

def search_right(conn, name):
    """GIUSTO: il testo viaggia come parametro, separato dalla query."""
    query = text("SELECT ragione_sociale, piano FROM clienti WHERE ragione_sociale = :name")
    return conn.execute(query, {"name": name}).all()

attack = "' OR '1'='1"

with engine.connect() as conn:
    print("nome normale, f-string:", search_wrong(conn, "Hotel Le Dune"))
    print("nome normale, parametro:", search_right(conn, "Hotel Le Dune"))

    rows = search_wrong(conn, attack)
    print("attacco, f-string:", len(rows), "clienti, il primo:", rows[0])
    print("attacco, parametro:", search_right(conn, attack))

with engine.connect() as conn:
    try:
        search_wrong(conn, "Pasticceria dell'Angolo")
    except ProgrammingError as error:
        print("apostrofo, f-string:", type(error.orig).__name__)
        print(str(error.orig).splitlines()[0])

with engine.connect() as conn:
    print("apostrofo, parametro:", search_right(conn, "Pasticceria dell'Angolo"))
