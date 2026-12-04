"""Schemi Pydantic degli spettatori."""
from pydantic import BaseModel, ConfigDict, Field


class SpectatorCreate(BaseModel):
    name: str = Field(min_length=1, max_length=20)


class SpectatorRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    spectator_id: int
    name: str


class SpectatorCard(SpectatorRead):
    """La risposta alla registrazione: l'unica volta in cui il token esce dall'API."""

    token: str
