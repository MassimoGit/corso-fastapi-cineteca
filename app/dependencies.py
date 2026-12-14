"""Le dependency dell'app: funzioni che FastAPI esegue prima dell'endpoint che le dichiara."""
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Header, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.database import Settings, engine, get_settings
from app.models import Director, Movie
from app.services import directors as directors_service
from app.services import movies as movies_service

SettingsDep = Annotated[Settings, Depends(get_settings)]


def get_session() -> Iterator[Session]:
    """Una Session per richiesta: la usano route, servizi e dati, e si chiude a richiesta finita."""
    # expire_on_commit=False: dopo il commit gli oggetti restano leggibili, senza una nuova SELECT
    with Session(engine, expire_on_commit=False) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def get_movie_or_404(movie_id: int, session: SessionDep) -> Movie:
    """Il film del path, oppure la risposta 404: il servizio solleva MovieNotFoundError e il gestore la traduce."""
    return movies_service.get_movie(session, movie_id)


MovieDep = Annotated[Movie, Depends(get_movie_or_404)]


def get_director_or_404(director_id: int, session: SessionDep) -> Director:
    """Il regista del path, oppure 404 tramite DirectorNotFoundError."""
    return directors_service.get_director(session, director_id)


DirectorDep = Annotated[Director, Depends(get_director_or_404)]


def get_spectator(settings: SettingsDep, x_spectator: Annotated[str, Header()]) -> str:
    """Lo spettatore che manda la richiesta, letto dall'header X-Spectator."""
    if x_spectator not in settings.spectators:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"unknown spectator {x_spectator}")
    return x_spectator


SpectatorDep = Annotated[str, Depends(get_spectator)]


def log_request(request: Request) -> None:
    """Dependency dell'intera app: scrive una riga per ogni richiesta che trova una route."""
    print(f"[request] {request.method} {request.url.path}")
