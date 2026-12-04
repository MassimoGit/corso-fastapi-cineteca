"""Model ORM della tabella movies."""
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Movie(Base):
    __tablename__ = "movies"

    movie_id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    director_id: Mapped[int]
    release_year: Mapped[int]
    runtime_min: Mapped[int]
    purchase_price_eur: Mapped[int]
    plot: Mapped[str | None] = mapped_column(Text)
