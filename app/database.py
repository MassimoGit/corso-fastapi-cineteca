"""Le impostazioni dell'app (variabili d'ambiente e .env) e la connessione al database della cineteca."""
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL, create_engine

# La cartella che contiene app/: il .env sta lì, accanto alla cartella app
BASE = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE / ".env", extra="ignore")

    db_user: str
    db_password: SecretStr
    db_host: str
    db_port: int = 5432
    db_name: str
    db_sslmode: str = "require"
    echo_sql: bool = False
    # Il pool di connessioni: quante tenerne aperte, quante in più concedere, quanto aspettare, se verificarle
    pool_size: int = 5
    max_overflow: int = 10
    pool_timeout: float = 30
    pool_pre_ping: bool = True
    app_name: str = "Cineteca API"
    app_version: str = "0.7.1"
    # Le tessere dei clienti della cineteca: chi può scrivere una recensione
    spectators: list[str] = ["giulia_88", "marco_cine", "anna_film", "luca_77"]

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

engine = create_engine(
    settings.database_url,
    echo=settings.echo_sql,
    pool_size=settings.pool_size,
    max_overflow=settings.max_overflow,
    pool_timeout=settings.pool_timeout,
    pool_pre_ping=settings.pool_pre_ping,
)


def get_settings() -> Settings:
    """Le Settings dell'app: la funzione che le routes dichiarano come dependency."""
    return settings
