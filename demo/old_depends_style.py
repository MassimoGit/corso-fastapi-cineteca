"""La forma vecchia di Depends, con la dependency come valore predefinito. Funziona uguale."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi import Depends, FastAPI

from app.database import Settings, get_settings

app = FastAPI()


@app.get("/")
def get_info(settings: Settings = Depends(get_settings)) -> dict:
    return {"name": settings.app_name, "version": settings.app_version}
