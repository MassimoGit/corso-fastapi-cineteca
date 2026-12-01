"""La prima connessione: create_engine non si collega a niente, connect sì."""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

BASE = Path(__file__).resolve().parents[1]
load_dotenv(BASE / ".env")

url = URL.create(
    "postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
    query={"sslmode": os.getenv("DB_SSLMODE", "require")},
)
engine = create_engine(url)
print("engine creato:", engine)

with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print("server:", version)
