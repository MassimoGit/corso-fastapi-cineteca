"""Model ORM della tabella spectators."""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Spectator(Base):
    """Uno spettatore con la sua tessera: il token è il segreto che lo identifica."""

    __tablename__ = "spectators"

    spectator_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), unique=True)
    token: Mapped[str] = mapped_column(String(64), unique=True)
