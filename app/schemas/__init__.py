"""Esporta gli schemi Pydantic della cineteca."""
from app.schemas.actors import ActorRead, CastRole, CastRoleCreate
from app.schemas.catalogue import CastMember, CatalogueRow, DirectorStats
from app.schemas.directors import DirectorCreate, DirectorRead
from app.schemas.movies import (
    DirectorAssignment,
    DirectorWithMovies,
    MovieBase,
    MovieCreate,
    MovieDetail,
    MovieForDirectorCreate,
    MovieRead,
    MovieUpdate,
    MovieWithDirector,
    MovieWithNewDirectorCreate,
    tidy_title,
)
from app.schemas.reviews import ReviewCreate, ReviewRead
from app.schemas.rooms import RoomRead
from app.schemas.spectators import SpectatorCard, SpectatorCreate, SpectatorRead
from app.schemas.users import Token, UserCreate, UserRead

__all__ = [
    "ActorRead",
    "CastMember",
    "CastRole",
    "CastRoleCreate",
    "CatalogueRow",
    "DirectorAssignment",
    "DirectorCreate",
    "DirectorRead",
    "DirectorStats",
    "DirectorWithMovies",
    "MovieBase",
    "MovieCreate",
    "MovieDetail",
    "MovieForDirectorCreate",
    "MovieRead",
    "MovieUpdate",
    "MovieWithDirector",
    "MovieWithNewDirectorCreate",
    "ReviewCreate",
    "ReviewRead",
    "RoomRead",
    "SpectatorCard",
    "SpectatorCreate",
    "SpectatorRead",
    "Token",
    "UserCreate",
    "UserRead",
    "tidy_title",
]
