"""Il .env non viene trovato: i campi sono None e int(os.getenv("DB_PORT")) protesta."""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

BASE = Path(__file__).resolve().parents[1]
found = load_dotenv(BASE / "env.txt")  # il file si chiama .env, non env.txt
print("file caricato:", found)

print("DB_HOST:", os.getenv("DB_HOST"))
url = URL.create(
    "postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)
engine = create_engine(url)
