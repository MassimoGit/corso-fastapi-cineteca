"""Errore comune: Depends(get_settings()) con le parentesi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from typing import Annotated

from fastapi import Depends, FastAPI

from app.database import Settings, get_settings

app = FastAPI()

WrongSettingsDep = Annotated[Settings, Depends(get_settings())]


@app.get("/name")
def get_name(settings: WrongSettingsDep) -> dict:
    return {"name": settings.app_name}
