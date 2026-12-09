"""Il punto di ingresso: crea l'app, registra i gestori degli errori e include i router."""
from typing import Annotated

from fastapi import Depends, FastAPI, Header, Request

from app.database import settings, Settings
from app.dependencies import SettingsDep, log_request
from app.errors import register_error_handlers
from app.routers import movies, reviews, rooms

app = FastAPI(title=settings.app_name, version=settings.app_version, dependencies=[Depends(log_request)])

register_error_handlers(app)

app.include_router(movies.router)
app.include_router(rooms.router)
app.include_router(reviews.router)


@app.get("/", tags=["info"])
def get_info(settings: SettingsDep) -> dict:
    return {"name": settings.app_name, "version": settings.app_version}



@app.get("/whoami")
def whoami( request : Request, x_spectator: Annotated[str | None, Header()] = None ) -> dict:
    print(request.headers.items())
    return {"spectator": x_spectator}