"""Classe Base dei model ORM nello schema cineteca."""
from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    metadata = MetaData(schema="cineteca")
