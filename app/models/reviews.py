"""Model ORM della tabella reviews."""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Review(Base):
    __tablename__ = "reviews"

    review_id: Mapped[int] = mapped_column(primary_key=True)
    movie_id: Mapped[int]
    author: Mapped[str] = mapped_column(String(20))
    rating: Mapped[int]
    text: Mapped[str] = mapped_column(String(500))
    has_spoilers: Mapped[bool]
