"""Una condizione SQL non è un booleano di Python: if e and non funzionano."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from models import Movie

try:
    if Movie.runtime_min > 150:
        print("lungo")
except TypeError as error:
    print("if:", type(error).__name__ + ":", error)

try:
    condition = Movie.runtime_min > 150 and Movie.release_year >= 2000
except TypeError as error:
    print("and:", type(error).__name__ + ":", error)

# Giusto: and_() oppure più condizioni dentro where(), oppure l'operatore & con le parentesi.
print((Movie.runtime_min > 150) & (Movie.release_year >= 2000))
