"""Schemi Pydantic dei film."""
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.schemas.actors import CastRole
from app.schemas.directors import DirectorRead


def tidy_title(value: str) -> str:
    """Toglie gli spazi in eccesso dentro il titolo e rifiuta un titolo vuoto."""
    cleaned = " ".join(value.split())
    if not cleaned:
        raise ValueError("title cannot be blank")
    return cleaned


class MovieBase(BaseModel):
    """I campi che un film ha sia quando entra sia quando esce."""

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    director_id: int = Field(ge=1)
    release_year: int = Field(ge=1888, le=2100)
    runtime_min: int = Field(ge=1, le=600)
    plot: str | None = Field(default=None, max_length=2000)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        return tidy_title(value)


class MovieCreate(MovieBase):
    purchase_price_eur: int = Field(ge=0)


class MovieRead(MovieBase):
    model_config = ConfigDict(from_attributes=True)

    movie_id: int


class MovieUpdate(BaseModel):
    """Tutti i campi di MovieCreate, ma nessuno obbligatorio: serve al PATCH."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str | None = Field(default=None, min_length=1, max_length=200)
    director_id: int | None = Field(default=None, ge=1)
    release_year: int | None = Field(default=None, ge=1888, le=2100)
    runtime_min: int | None = Field(default=None, ge=1, le=600)
    purchase_price_eur: int | None = Field(default=None, ge=0)
    plot: str | None = Field(default=None, max_length=2000)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str | None) -> str | None:
        # Il validator vede anche un "title": null esplicito.
        return value if value is None else tidy_title(value)

    @model_validator(mode="after")
    def reject_null_fields(self):
        # Solo plot può essere azzerato: per gli altri campi null non ha senso.
        for name in self.model_fields_set:
            if name != "plot" and getattr(self, name) is None:
                raise ValueError(f"{name} cannot be null")
        return self


# Schemi annidati costruiti dalle relationship: il film con il suo regista e il suo cast.
class MovieDetail(MovieRead):
    director: DirectorRead
    cast: list[CastRole]


class MovieWithDirector(MovieRead):
    director: DirectorRead


class DirectorWithMovies(DirectorRead):
    movies: list[MovieRead]


class MovieForDirectorCreate(BaseModel):
    """Dati di un nuovo film quando il regista arriva dal path o viene creato insieme."""

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    release_year: int = Field(ge=1888, le=2100)
    runtime_min: int = Field(ge=1, le=600)
    purchase_price_eur: int = Field(ge=0)
    plot: str | None = Field(default=None, max_length=2000)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        return tidy_title(value)


class MovieWithNewDirectorCreate(MovieForDirectorCreate):
    director_name: str = Field(min_length=1, max_length=100)


class DirectorAssignment(BaseModel):
    director_id: int = Field(ge=1)
