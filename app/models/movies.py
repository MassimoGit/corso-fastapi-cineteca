"""Model ORM della tabella movies."""
from sqlalchemy import ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Movie(Base):
    __tablename__ = "movies"
    __table_args__ = (UniqueConstraint("title", "release_year", name="movies_title_release_year_key"),)

    movie_id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    director_id: Mapped[int] = mapped_column(ForeignKey("directors.director_id"))
    release_year: Mapped[int]
    runtime_min: Mapped[int]
    purchase_price_eur: Mapped[int]
    plot: Mapped[str | None] = mapped_column(Text)

    director: Mapped["Director"] = relationship(back_populates="movies")
    cast: Mapped[list["MovieActor"]] = relationship(
        back_populates="movie", order_by="MovieActor.actor_id", cascade="all, delete-orphan"
    )
