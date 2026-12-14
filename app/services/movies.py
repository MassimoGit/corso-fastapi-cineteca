"""Le regole sui film. Non sa niente di HTTP: se qualcosa non va solleva un'eccezione del dominio."""
from sqlalchemy.orm import Session

from app.data import movies as movies_data
from app.errors import MovieNotFoundError
from app.models import Director, Movie, MovieActor
from app.schemas import CastRoleCreate, MovieCreate, MovieForDirectorCreate, MovieWithNewDirectorCreate


def list_movies(
    session: Session, director_id: int | None, max_runtime: int | None, search: str | None
) -> list[Movie]:
    return movies_data.list_movies(session, director_id, max_runtime, search)


def get_movie(session: Session, movie_id: int) -> Movie:
    """Regola: il film deve esistere."""
    movie = movies_data.get_movie(session, movie_id)
    if movie is None:
        raise MovieNotFoundError(movie_id)
    return movie


def create_movie(session: Session, movie: MovieCreate) -> Movie:
    # Il titolo doppio e il regista che non esiste li rifiuta il database: lo dice MovieConflictError.
    created = movies_data.create_movie(session, movie.model_dump())
    session.commit()
    return created


def update_movie(session: Session, movie: Movie, changes: dict) -> Movie:
    updated = movies_data.update_movie(session, movie, changes)
    session.commit()
    return updated


def delete_movie(session: Session, movie: Movie) -> None:
    movies_data.delete_movie(session, movie)
    session.commit()


def list_catalogue(session: Session) -> list[tuple]:
    return movies_data.list_catalogue(session)


def list_cast(session: Session, movie_id: int) -> list[tuple]:
    get_movie(session, movie_id)  # regola: il film deve esistere, altrimenti MovieNotFoundError
    return movies_data.list_cast(session, movie_id)


def get_movie_detail(session: Session, movie_id: int) -> Movie:
    movie = movies_data.get_movie_detail(session, movie_id)
    if movie is None:
        raise MovieNotFoundError(movie_id)
    return movie


def list_movies_with_director(session: Session) -> list[Movie]:
    return movies_data.list_movies_with_director(session)


def list_cast_roles(session: Session, movie_id: int) -> list[tuple[str, str]]:
    get_movie(session, movie_id)
    return movies_data.list_cast_roles(session, movie_id)


def add_movie_to_director(session: Session, director: Director, movie: MovieForDirectorCreate) -> Movie:
    created = movies_data.add_movie_to_director(session, director, movie.model_dump())
    session.commit()
    return created


def create_movie_with_director(session: Session, payload: MovieWithNewDirectorCreate) -> Movie:
    values = payload.model_dump(exclude={"director_name"})
    created = movies_data.create_movie_with_director(session, payload.director_name, values)
    session.commit()
    return created


def assign_director(session: Session, movie: Movie, new_director: Director) -> Movie:
    updated = movies_data.assign_director(session, movie, new_director)
    session.commit()
    return updated


def add_cast_member(session: Session, movie: Movie, role: CastRoleCreate) -> MovieActor:
    created = movies_data.add_cast_member(session, movie, role.actor_id, role.character_name)
    session.commit()
    return created
