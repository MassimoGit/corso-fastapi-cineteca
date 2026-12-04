"""Esporta gli schemi Pydantic della cineteca."""
from app.schemas.actors import ActorRead, CastRole
from app.schemas.catalogue import CastMember, CatalogueRow, DirectorStats
from app.schemas.directors import DirectorCreate, DirectorRead
from app.schemas.movies import MovieBase, MovieCreate, MovieDetail, MovieRead, MovieUpdate, tidy_title
from app.schemas.reviews import ReviewCreate, ReviewRead
from app.schemas.rooms import RoomRead
from app.schemas.spectators import SpectatorCard, SpectatorCreate, SpectatorRead
from app.schemas.users import Token, UserCreate, UserRead

__all__ = [
    "ActorRead",
    "CastMember",
    "CastRole",
    "CatalogueRow",
    "DirectorCreate",
    "DirectorRead",
    "DirectorStats",
    "MovieBase",
    "MovieCreate",
    "MovieDetail",
    "MovieRead",
    "MovieUpdate",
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
