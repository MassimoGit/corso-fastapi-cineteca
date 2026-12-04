"""Schemi Pydantic dei registi."""
from pydantic import BaseModel, ConfigDict, Field


class DirectorRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    director_id: int
    name: str


class DirectorCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
