"""Le routes dei registi."""
from fastapi import APIRouter, status

from app.dependencies import DirectorDep, SessionDep
from app.schemas import DirectorCreate, DirectorRead, DirectorWithMovies, MovieForDirectorCreate, MovieRead
from app.services import directors as directors_service
from app.services import movies as movies_service

router = APIRouter(prefix="/directors", tags=["directors"])


@router.get("")
def list_directors(session: SessionDep) -> list[DirectorRead]:
    return directors_service.list_directors(session)


@router.get("/with-movies")
def list_directors_with_movies(session: SessionDep) -> list[DirectorWithMovies]:
    return directors_service.list_directors_with_movies(session)


@router.get("/{director_id}", responses={404: {"description": "The director does not exist"}})
def get_director(director: DirectorDep) -> DirectorWithMovies:
    return director


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "A director with this name already exists"}},
)
def create_director(director: DirectorCreate, session: SessionDep) -> DirectorRead:
    return directors_service.create_director(session, director.name)


@router.post(
    "/{director_id}/movies",
    status_code=status.HTTP_201_CREATED,
    responses={
        404: {"description": "The director does not exist"},
        409: {"description": "Movie already in the catalogue"},
    },
)
def add_movie_to_director(
    director: DirectorDep, movie: MovieForDirectorCreate, session: SessionDep
) -> MovieRead:
    return movies_service.add_movie_to_director(session, director, movie)
