"""Senza il nome dello schema, la tabella rooms non si trova."""

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url())

with engine.connect() as conn:
    print(conn.execute(text("SELECT count(*) FROM rooms")).scalar())
