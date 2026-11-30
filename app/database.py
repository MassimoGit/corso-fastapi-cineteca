"""Le impostazioni dell'app (variabili d'ambiente e .env) e la connessione al database della cineteca."""
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL, create_engine

# La cartella che contiene app/: il .env sta lì, oppure nella cartella codice/ del repository del corso
BASE = Path(__file__).resolve().parent.parent
ENV_FILE = BASE / ".env" if (BASE / ".env").exists() else BASE.parent / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")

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
    app_version: str = "0.10.1"
    # La chiave di amministrazione: nel .env, mai nel codice. SecretStr non la fa comparire nei print e nei log.
    admin_api_key: SecretStr
    # La chiave per firmare i JWT, l'algoritmo consentito e la durata di validità in minuti
    jwt_secret_key: SecretStr
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 30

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
