"""Una variabile obbligatoria mancante: l'errore arriva subito, all'avvio."""
from pydantic import SecretStr, ValidationError
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_user: str
    db_password: SecretStr
    db_host: str
    db_name: str
    db_echo: bool = False


try:
    Settings()
except ValidationError as error:
    print(error)
