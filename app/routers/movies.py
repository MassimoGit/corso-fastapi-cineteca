"""Le routes dei film."""
from fastapi import APIRouter, Depends, status

from app.dependencies import MovieDep, SessionDep, require_api_key
from app.schemas import (
    CastMember,
    CastRole,
    CastRoleCreate,
    DirectorAssignment,
    MovieCreate,
    MovieDetail,
    MovieRead,
    MovieUpdate,
    MovieWithDirector,
    MovieWithNewDirectorCreate,
)
from app.services import directors as directors_service
from app.services import movies as movies_service

# Le letture sono libere
router = APIRouter(prefix="/movies", tags=["movies"])

# Le scritture vogliono la chiave: la dependency del router vale per ogni route che si aggiunge qui sotto
admin_router = APIRouter(
    prefix="/movies",
    tags=["movies"],
    dependencies=[Depends(require_api_key)],
    responses={401: {"description": "Missing or invalid API key"}},
)


@router.get("")
def list_movies(
    session: SessionDep,
    director_id: int | None = None,
    max_runtime: int | None = None,
    search: str | None = None,
) -> list[MovieRead]:
    return movies_service.list_movies(session, director_id, max_runtime, search)


@router.get("/with-director")
def list_movies_with_director(session: SessionDep) -> list[MovieWithDirector]:
    return movies_service.list_movies_with_director(session)


@router.get("/{movie_id}", responses={404: {"description": "The movie does not exist"}})
def get_movie(movie: MovieDep) -> MovieRead:
    return movie


@router.get("/{movie_id}/detail", responses={404: {"description": "The movie does not exist"}})
def get_movie_detail(movie_id: int, session: SessionDep) -> MovieDetail:
    return movies_service.get_movie_detail(session, movie_id)


@router.get("/{movie_id}/cast", responses={404: {"description": "The movie does not exist"}})
def list_cast(movie_id: int, session: SessionDep) -> list[CastMember]:
    return movies_service.list_cast(session, movie_id)


@router.get("/{movie_id}/cast-roles", responses={404: {"description": "The movie does not exist"}})
def list_cast_roles(movie_id: int, session: SessionDep) -> list[CastMember]:
    roles = movies_service.list_cast_roles(session, movie_id)
    return [{"actor": actor, "character": character} for actor, character in roles]


@admin_router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "Movie already in the catalogue or director_id not found"}},
)
def create_movie(movie: MovieCreate, session: SessionDep) -> MovieRead:
    return movies_service.create_movie(session, movie)


@admin_router.post(
    "/with-director",
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "Movie or director already in the catalogue"}},
)
def create_movie_with_director(
    payload: MovieWithNewDirectorCreate, session: SessionDep
) -> MovieWithDirector:
    return movies_service.create_movie_with_director(session, payload)


@admin_router.post(
    "/{movie_id}/cast",
    status_code=status.HTTP_201_CREATED,
    responses={
        404: {"description": "The movie does not exist"},
        409: {"description": "Actor does not exist or role already present"},
    },
)
def add_cast_member(movie: MovieDep, role: CastRoleCreate, session: SessionDep) -> CastRole:
    return movies_service.add_cast_member(session, movie, role)


@admin_router.patch(
    "/{movie_id}",
    responses={
        404: {"description": "The movie does not exist"},
        409: {"description": "Movie already in the catalogue or director_id not found"},
    },
)
def update_movie(movie: MovieDep, changes: MovieUpdate, session: SessionDep) -> MovieRead:
    return movies_service.update_movie(session, movie, changes.model_dump(exclude_unset=True))


@admin_router.patch(
    "/{movie_id}/director",
    responses={404: {"description": "The movie or director does not exist"}},
)
def assign_director(
    movie: MovieDep, body: DirectorAssignment, session: SessionDep
) -> MovieWithDirector:
    new_director = directors_service.get_director(session, body.director_id)
    return movies_service.assign_director(session, movie, new_director)


@admin_router.delete(
    "/{movie_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "The movie does not exist"}},
)
def delete_movie(movie: MovieDep, session: SessionDep) -> None:
    movies_service.delete_movie(session, movie)
