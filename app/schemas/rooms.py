"""Schemi Pydantic delle sale."""
from pydantic import BaseModel, ConfigDict


class RoomRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    room_id: int
    code: str
    name: str
    seats: int
    is_accessible: bool
