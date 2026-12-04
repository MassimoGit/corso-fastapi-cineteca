"""Esporta Base e i model ORM della cineteca."""
# L'ordine degli import è quello in cui le tabelle entrano in Base.metadata: decide l'ordine dei CREATE TABLE.
from app.models.base import Base
from app.models.rooms import Room
from app.models.directors import Director
from app.models.movies import Movie
from app.models.actors import Actor
from app.models.movie_actors import MovieActor
from app.models.screenings import Screening
from app.models.reviews import Review
from app.models.spectators import Spectator
from app.models.users import User

__all__ = [
    "Actor",
    "Base",
    "Director",
    "Movie",
    "MovieActor",
    "Review",
    "Room",
    "Screening",
    "Spectator",
    "User",
]
