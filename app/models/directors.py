"""Model ORM della tabella directors."""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Director(Base):
    __tablename__ = "directors"

    director_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)

    movies: Mapped[list["Movie"]] = relationship(back_populates="director", order_by="Movie.movie_id")
