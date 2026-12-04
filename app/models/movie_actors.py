"""Model ORM della tabella ponte movie_actors (il cast dei film)."""
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class MovieActor(Base):
    """Tabella ponte del molti a molti: la Primary Key sta su due colonne, e c'è una colonna sua."""

    __tablename__ = "movie_actors"

    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.movie_id", ondelete="CASCADE"), primary_key=True)
    actor_id: Mapped[int] = mapped_column(ForeignKey("actors.actor_id", ondelete="CASCADE"), primary_key=True)
    character_name: Mapped[str] = mapped_column(String(100))

    movie: Mapped["Movie"] = relationship(back_populates="cast")
    actor: Mapped["Actor"] = relationship()
