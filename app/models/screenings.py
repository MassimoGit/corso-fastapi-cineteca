"""Model ORM della tabella screenings."""
from datetime import datetime
from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Screening(Base):
    __tablename__ = "screenings"

    screening_id: Mapped[int] = mapped_column(primary_key=True)
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.movie_id"))
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.room_id"))
    starts_at: Mapped[datetime]
    ticket_price_eur: Mapped[Decimal] = mapped_column(Numeric(5, 2))
