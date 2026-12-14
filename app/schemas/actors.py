"""Schemi Pydantic degli attori e del cast di un film."""
from pydantic import BaseModel, ConfigDict, Field


class ActorRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    actor_id: int
    name: str


# Schemi annidati costruiti dalle relationship: il film con il suo regista e il suo cast.
class CastRole(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    character_name: str
    actor: ActorRead


class CastRoleCreate(BaseModel):
    """Dati per aggiungere un attore con il suo personaggio al cast di un film."""

    model_config = ConfigDict(str_strip_whitespace=True)

    actor_id: int = Field(ge=1)
    character_name: str = Field(min_length=1, max_length=100)
