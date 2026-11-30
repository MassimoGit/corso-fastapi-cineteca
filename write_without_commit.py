"""Scrivere senza commit: la modifica sparisce alla chiusura della connection."""

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url())
SEATS = text("SELECT seats FROM cineteca.rooms WHERE code = 'S1'")

with engine.connect() as conn:
    conn.execute(text("UPDATE cineteca.rooms SET seats = 130 WHERE code = 'S1'"))
    print("dentro il blocco, posti della sala S1:", conn.execute(SEATS).scalar())

with engine.connect() as conn:
    print("in una nuova connection, posti della sala S1:", conn.execute(SEATS).scalar())
