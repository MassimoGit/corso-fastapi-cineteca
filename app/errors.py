"""Le eccezioni del dominio della cineteca e il modo in cui diventano risposte HTTP."""
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


class MovieNotFoundError(Exception):
    """Il film cercato non è nel catalogo."""

    def __init__(self, movie_id: int):
        super().__init__(f"movie {movie_id} not found")


class DirectorNotFoundError(Exception):
    """Il regista cercato non esiste."""

    def __init__(self, director_id: int):
        super().__init__(f"director {director_id} not found")


class RoomNotFoundError(Exception):
    """La sala cercata non esiste."""

    def __init__(self, code: str):
        super().__init__(f"room {code} not found")


class MovieConflictError(Exception):
    """Il database ha rifiutato il film: titolo e anno già presenti, oppure regista che non esiste."""

    def __init__(self, message: str = "movie already in the catalogue or director_id not found"):
        super().__init__(message)


class CastConflictError(Exception):
    """Il database ha rifiutato il ruolo: attore che non esiste, oppure già nel cast del film."""

    def __init__(self, actor_id: int):
        super().__init__(f"actor {actor_id} does not exist or is already in the cast")


class DirectorConflictError(Exception):
    """Esiste già un regista con questo nome."""

    def __init__(self, name: str):
        super().__init__(f"director {name} already exists")


class SpectatorConflictError(Exception):
    """Esiste già uno spettatore con questo nome."""

    def __init__(self, name: str):
        super().__init__(f"spectator {name} already exists")


class UserConflictError(Exception):
    """Esiste già un utente con questo username."""

    def __init__(self, username: str):
        super().__init__(f"user {username} already exists")


# Quale status HTTP corrisponde a quale eccezione del dominio. È l'unico punto che conosce entrambi i mondi.
STATUS_BY_ERROR = {
    MovieNotFoundError: status.HTTP_404_NOT_FOUND,
    DirectorNotFoundError: status.HTTP_404_NOT_FOUND,
    RoomNotFoundError: status.HTTP_404_NOT_FOUND,
    MovieConflictError: status.HTTP_409_CONFLICT,
    CastConflictError: status.HTTP_409_CONFLICT,
    DirectorConflictError: status.HTTP_409_CONFLICT,
    SpectatorConflictError: status.HTTP_409_CONFLICT,
    UserConflictError: status.HTTP_409_CONFLICT,
}


def handle_domain_error(request: Request, exc: Exception):
    return JSONResponse(status_code=STATUS_BY_ERROR[type(exc)], content={"detail": str(exc)})


def handle_validation_error(request: Request, exc: RequestValidationError):
    errors = {}
    for error in exc.errors():
        # loc è ("path", "movie_id"), ("body", "title") oppure ("body",): la sorgente si toglie
        parts = error["loc"][1:] or error["loc"]
        field = ".".join(str(part) for part in parts)
        message = error["msg"].removeprefix("Value error, ")
        if field not in errors:
            errors[field] = []
        # lo stesso errore può arrivare due volte: se ne tiene una copia sola
        if message not in errors[field]:
            errors[field].append(message)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"detail": "validation failed", "errors": errors},
    )


def register_error_handlers(app: FastAPI) -> None:
    """Collega ogni eccezione al suo gestore. add_exception_handler è ciò che fa la chiocciola @app.exception_handler."""
    for error_class in STATUS_BY_ERROR:
        app.add_exception_handler(error_class, handle_domain_error)
    app.add_exception_handler(RequestValidationError, handle_validation_error)
