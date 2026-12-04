"""Schemi Pydantic delle righe delle query del catalogo."""
from pydantic import BaseModel


# Schemi per le righe delle query: i nomi dei campi sono le etichette (label) scelte nella query,
# e non devono essere per forza colonne di un model.
class CatalogueRow(BaseModel):
    movie_id: int
    title: str
    release_year: int
    director_name: str


class CastMember(BaseModel):
    actor: str
    character: str


class DirectorStats(BaseModel):
    director: str
    movies: int
