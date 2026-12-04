"""Model ORM della tabella rooms."""
from sqlalchemy import CheckConstraint, String, false
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Room(Base):
    __tablename__ = "rooms"
    __table_args__ = (CheckConstraint("seats > 0", name="rooms_seats_check"),)

    room_id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(10), unique=True)
    name: Mapped[str] = mapped_column(String(50))
    seats: Mapped[int]
    is_accessible: Mapped[bool] = mapped_column(server_default=false())
