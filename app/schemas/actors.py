"""Schemi Pydantic degli attori e del cast di un film."""
from pydantic import BaseModel, ConfigDict


class ActorRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    actor_id: int
    name: str


# Schemi annidati costruiti dalle relationship: il film con il suo regista e il suo cast.
class CastRole(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    character_name: str
    actor: ActorRead
