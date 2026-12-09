"""Errore comune: nell'alias manca Depends(...), quindi get_settings non è una dependency."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from typing import Annotated

from fastapi import FastAPI

from app.database import Settings, get_settings

app = FastAPI()

WrongSettingsDep = Annotated[Settings, get_settings]


@app.get("/")
def get_info(settings: WrongSettingsDep) -> dict:
    return {"name": settings.app_name, "version": settings.app_version}
