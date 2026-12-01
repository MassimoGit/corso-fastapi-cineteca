import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi import FastAPI

from circular_demo import errors  # noqa: F401

app = FastAPI()
