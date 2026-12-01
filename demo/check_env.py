"""Controlla che il file .env accanto a questo script contenga i campi del database."""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE = Path(__file__).resolve().parents[1]
load_dotenv(BASE / ".env")

fields = ("DB_USER", "DB_PASSWORD", "DB_HOST", "DB_NAME")
present = {name: os.getenv(name) is not None for name in fields}
print("campi trovati:", present)
