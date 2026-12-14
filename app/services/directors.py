"""Le regole sui registi."""
from sqlalchemy.orm import Session

from app.data import directors as directors_data
from app.errors import DirectorNotFoundError
from app.models import Director


def list_directors(session: Session) -> list[Director]:
    return directors_data.list_directors(session)


def get_director(session: Session, director_id: int) -> Director:
    """Regola: il regista deve esistere."""
    director = directors_data.get_director(session, director_id)
    if director is None:
        raise DirectorNotFoundError(director_id)
    return director


def list_directors_with_movies(session: Session) -> list[Director]:
    return directors_data.list_directors_with_movies(session)


def create_director(session: Session, name: str) -> Director:
    created = directors_data.create_director(session, name)
    session.commit()
    return created


def movies_per_director(session: Session) -> list[tuple[str, int]]:
    return directors_data.movies_per_director(session)
