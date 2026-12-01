"""Errore comune: nell'alias manca Depends(...), quindi pagination non è una dependency."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from typing import Annotated

from fastapi import FastAPI

from app.dependencies import pagination

app = FastAPI()

WrongPageDep = Annotated[dict, pagination]


@app.get("/movies")
def list_movies(page: WrongPageDep) -> dict:
    return page
