"""Schemi Pydantic degli utenti e del token di accesso."""
from pydantic import BaseModel, ConfigDict, Field, SecretStr


class UserCreate(BaseModel):
    """Dati di registrazione: niente campo role (mass assignment) e password protetta da SecretStr."""

    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=3, max_length=50)
    password: SecretStr = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    """Risposta pubblica di un utente: mai la password né il suo hash."""

    model_config = ConfigDict(from_attributes=True)

    user_id: int
    username: str
    role: str


class Token(BaseModel):
    """Risposta standard del endpoint /token per il Bearer token."""

    access_token: str
    token_type: str = "bearer"
