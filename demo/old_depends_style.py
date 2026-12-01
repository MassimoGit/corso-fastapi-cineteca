"""La forma vecchia di Depends, con la dependency come valore predefinito. Funziona uguale."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi import Depends, FastAPI

from app.dependencies import pagination

app = FastAPI()


@app.get("/movies")
def list_movies(page: dict = Depends(pagination)) -> dict:
    return page
