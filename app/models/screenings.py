"""Model ORM della tabella screenings."""
from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Screening(Base):
    __tablename__ = "screenings"

    screening_id: Mapped[int] = mapped_column(primary_key=True)
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.movie_id", ondelete="CASCADE"))
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.room_id"))
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    ticket_price_eur: Mapped[Decimal] = mapped_column(Numeric(5, 2))
