"""Dependency su un intero router: protegge tutte le routes di /staff con l'header X-Staff."""
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException, status


def require_staff(x_staff: Annotated[str, Header()]) -> None:
    if x_staff != "admin":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="staff only")


staff_router = APIRouter(
    prefix="/staff",
    tags=["staff"],
    dependencies=[Depends(require_staff)],
)


@staff_router.get("/rooms")
def list_staff_rooms() -> list[str]:
    return ["S1", "S2"]


app = FastAPI()
app.include_router(staff_router)
