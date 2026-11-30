"""Il search_path di una connessione Python è lo stesso di DBeaver."""

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url())

with engine.connect() as conn:
    print("search_path:", conn.execute(text("SHOW search_path")).scalar())
    print("utente e database:", conn.execute(text("SELECT current_user, current_database()")).first())
    print("clienti, senza schema:", conn.execute(text("SELECT count(*) FROM clienti")).scalar())
