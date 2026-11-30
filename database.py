"""Connessione al database della cineteca, configurata dalle Settings lette dal file .env."""
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL, create_engine

BASE = Path(__file__).resolve().parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE / ".env", extra="ignore")

    db_user: str
    db_password: SecretStr
    db_host: str
    db_port: int = 5432
    db_name: str
    db_sslmode: str = "require"
    echo_sql: bool = False
    app_name: str = "Cineteca API"
    app_version: str = "0.5.0"

    @property
    def database_url(self) -> URL:
        """Costruisce l'URL di connessione dai campi separati (URL codifica i caratteri speciali)."""
        return URL.create(
            "postgresql+psycopg",
            username=self.db_user,
            password=self.db_password.get_secret_value(),
            host=self.db_host,
            port=self.db_port,
            database=self.db_name,
            query={"sslmode": self.db_sslmode},
        )


settings = Settings()
engine = create_engine(settings.database_url, echo=settings.echo_sql)
