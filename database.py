"""Connessione al database della cineteca."""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

BASE = Path(__file__).resolve().parent


def make_url() -> URL:
    """Legge il .env della cartella e costruisce l'URL di connessione."""
    load_dotenv(BASE / ".env")
    return URL.create(
        "postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME"),
        query={"sslmode": os.getenv("DB_SSLMODE", "require")},
    )


engine = create_engine(make_url(), echo=True)
