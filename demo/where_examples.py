"""Esempi ordinati di where: semplice, AND insieme/a step, OR insieme/a step, is_(None)/is_not(None)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import and_, create_engine, or_, select
from sqlalchemy.orm import Session

from database import make_url
from models import Movie

engine = create_engine(make_url())


def show_case(session: Session, label: str, query) -> None:
    titles = [movie.title for movie in session.scalars(query).all()]
    where_clause = query.whereclause
    print(f"=== {label}")
    print("WHERE:", where_clause)
    print("risultati:", titles)


with Session(engine) as session:
    # 1. where semplice
    q1 = select(Movie).where(Movie.runtime_min > 150).order_by(Movie.movie_id)
    show_case(session, "1. where semplice", q1)

    # 2. AND con tutte le condizioni insieme (virgola o and_ producono lo stesso SQL)
    q2_comma = select(Movie).where(Movie.director_id == 1, Movie.release_year >= 2010).order_by(Movie.movie_id)
    q2_and = select(Movie).where(and_(Movie.director_id == 1, Movie.release_year >= 2010)).order_by(Movie.movie_id)
    show_case(session, "2a. AND insieme (virgola)", q2_comma)
    show_case(session, "2b. AND insieme (and_)", q2_and)

    # 3. AND costruito a step (con filtri opzionali)
    director_id = 1
    min_year = 2010
    q3 = select(Movie).order_by(Movie.movie_id)
    if director_id is not None:
        q3 = q3.where(Movie.director_id == director_id)
    if min_year is not None:
        q3 = q3.where(Movie.release_year >= min_year)
    show_case(session, "3. AND a step", q3)

    # 4. OR con tutte le condizioni insieme
    q4 = select(Movie).where(or_(Movie.director_id == 1, Movie.release_year < 1970)).order_by(Movie.movie_id)
    show_case(session, "4. OR insieme", q4)

    # 5. OR a step: concatenare .where() fa sempre AND, quindi serve una lista di condizioni
    q5_wrong = select(Movie).where(Movie.director_id == 1).where(Movie.release_year < 1970).order_by(Movie.movie_id)
    show_case(session, "5a. .where().where() fa AND (non OR)", q5_wrong)

    conditions = []
    if True:  # es. filtro regista passato
        conditions.append(Movie.director_id == 1)
    if True:  # es. filtro anno passato
        conditions.append(Movie.release_year < 1970)
    q5_right = select(Movie).order_by(Movie.movie_id)
    if conditions:
        q5_right = q5_right.where(or_(*conditions))
    show_case(session, "5b. OR a step con lista e or_(*conditions)", q5_right)

    # 6. is_(None), is_not(None) e combinazione con AND
    q6_null = select(Movie).where(Movie.plot.is_(None)).order_by(Movie.movie_id)
    q6_not_null = select(Movie).where(Movie.plot.is_not(None)).order_by(Movie.movie_id)
    q6_and_together = select(Movie).where(Movie.plot.is_(None), Movie.runtime_min > 150).order_by(Movie.movie_id)
    q6_and_steps = select(Movie).where(Movie.plot.is_(None)).where(Movie.runtime_min > 150).order_by(Movie.movie_id)
    show_case(session, "6a. is_(None)", q6_null)
    show_case(session, "6b. is_not(None)", q6_not_null)
    show_case(session, "6c. is_(None) + AND insieme", q6_and_together)
    show_case(session, "6d. is_(None) + AND a step", q6_and_steps)
