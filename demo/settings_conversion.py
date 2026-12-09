"""Un .env dà solo stringhe: os.getenv le lascia tali, Settings le converte."""
import os

from pydantic import ValidationError
from pydantic_settings import BaseSettings


class Flags(BaseSettings):
    db_echo: bool = False


print(f"{'DB_ECHO':9}{'bool(getenv)':14}Settings")
for value in ["true", "false", "1", "off", "maybe"]:
    os.environ["DB_ECHO"] = value
    try:
        converted = Flags().db_echo
    except ValidationError as error:
        converted = error.errors()[0]["msg"]
    print(f"{value:9}{bool(os.getenv('DB_ECHO'))!s:14}{converted}")
