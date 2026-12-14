"""Il livello dati dei film: l'unico che parla con il database. Riceve la Session, non la apre e non fa commit."""
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload, selectinload

from app.errors import CastConflictError, MovieConflictError
from app.models import Actor, Director, Movie, MovieActor


def list_movies(
    session: Session, director_id: int | None, max_runtime: int | None, search: str | None
) -> list[Movie]:
    query = select(Movie).order_by(Movie.movie_id)
    if director_id is not None:
        query = query.where(Movie.director_id == director_id)
    if max_runtime is not None:
        query = query.where(Movie.runtime_min <= max_runtime)
    if search is not None:
        query = query.where(Movie.title.ilike(f"%{search}%"))
    return session.scalars(query).all()


def get_movie(session: Session, movie_id: int) -> Movie | None:
    """Il film con questo id, oppure None: cosa farne lo decide il servizio."""
    return session.get(Movie, movie_id)


def create_movie(session: Session, values: dict) -> Movie:
    movie = Movie(**values)
    session.add(movie)
    _flush(session)
    return movie


def update_movie(session: Session, movie: Movie, changes: dict) -> Movie:
    """Applica i campi cambiati sul film già caricato."""
    for name, value in changes.items():
        setattr(movie, name, value)
    _flush(session)
    return movie


def delete_movie(session: Session, movie: Movie) -> None:
    """Segna il film per la cancellazione nella Session corrente."""
    session.delete(movie)


def _flush(session: Session, conflict: Exception | None = None) -> None:
    """Manda le modifiche al database: un vincolo violato diventa conflict, o MovieConflictError se manca."""
    try:
        session.flush()
    except IntegrityError:
        raise conflict or MovieConflictError()


def list_catalogue(session: Session) -> list[tuple]:
    """I film con il nome del regista: righe di colonne di due tabelle, non oggetti Movie."""
    query = (
        select(Movie.movie_id, Movie.title, Movie.release_year, Director.name.label("director_name"))
        .join(Director)
        .order_by(Movie.movie_id)
    )
    return session.execute(query).all()


def list_cast(session: Session, movie_id: int) -> list[tuple]:
    """Gli attori di un film con il personaggio, che sta nella tabella ponte."""
    query = (
        select(Actor.name.label("actor"), MovieActor.character_name.label("character"))
        .join(MovieActor, MovieActor.actor_id == Actor.actor_id)
        .where(MovieActor.movie_id == movie_id)
        .order_by(Actor.name)
    )
    return session.execute(query).all()


def get_movie_detail(session: Session, movie_id: int) -> Movie | None:
    """Il film con regista e cast già caricati: 3 query in tutto, qualunque sia il numero di attori."""
    query = (
        select(Movie)
        .where(Movie.movie_id == movie_id)
        .options(joinedload(Movie.director), selectinload(Movie.cast).selectinload(MovieActor.actor))
    )
    return session.scalars(query).one_or_none()


def list_movies_with_director(session: Session) -> list[Movie]:
    """I film con il regista già caricato nella stessa query via joinedload."""
    query = select(Movie).options(joinedload(Movie.director)).order_by(Movie.movie_id)
    return session.scalars(query).all()


def list_cast_roles(session: Session, movie_id: int) -> list[tuple[str, str]]:
    """Naviga Movie.cast -> MovieActor -> Actor per leggere attori e personaggi."""
    movie = session.get(Movie, movie_id)
    if movie is None:
        return []
    return [(role.actor.name, role.character_name) for role in movie.cast]


def add_movie_to_director(session: Session, director: Director, values: dict) -> Movie:
    """Crea un nuovo film collegandolo a un regista già esistente tramite Director.movies."""
    movie = Movie(**values)
    director.movies.append(movie)
    _flush(session, MovieConflictError("movie already in the catalogue"))
    return movie


def create_movie_with_director(session: Session, director_name: str, values: dict) -> Movie:
    """Crea un film collegandolo a un nuovo regista tramite relationship."""
    movie = Movie(**values, director=Director(name=director_name))
    session.add(movie)
    _flush(session, MovieConflictError("movie or director already in the catalogue"))
    return movie


def assign_director(session: Session, movie: Movie, new_director: Director) -> Movie:
    """Riassegna il regista di un film modificando l'attributo relationship."""
    movie.director = new_director
    _flush(session)
    return movie


def add_cast_member(session: Session, movie: Movie, actor_id: int, character_name: str) -> MovieActor:
    """Aggiunge un ruolo al cast del film tramite la lista Movie.cast."""
    role = MovieActor(actor_id=actor_id, character_name=character_name)
    movie.cast.append(role)
    _flush(session, CastConflictError(actor_id))
    return role
