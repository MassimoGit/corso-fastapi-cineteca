"""Cercare i film senza trama: is_(None) funziona, "is None" di Python no."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from database import make_url
from models import Movie

engine = create_engine(make_url())

with Session(engine) as session:
    wrong = select(Movie).where(Movie.plot is None)  # SBAGLIATO: "is" è un operatore di Python
    print("SQL di where(Movie.plot is None):")
    print(wrong)
    print("film trovati:", len(session.scalars(wrong).all()))

    right = select(Movie).where(Movie.plot.is_(None))
    print("SQL di where(Movie.plot.is_(None)):")
    print(right)
    print("film trovati:", len(session.scalars(right).all()))
