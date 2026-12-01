# Cineteca API: codice della lezione API02

Server FastAPI della cineteca con parametri e schemi Pydantic (fine API02).
Confronto con la lezione precedente: `git diff main api02`.

## Progetto Cineteca (in radice)

- `cineteca_api.py`: l'applicazione FastAPI con path parameter, query parameter e modelli Pydantic.
- `pyproject.toml` e `uv.lock`: dipendenze gestite con `uv`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev cineteca_api.py
```

## Script di esempio (`demo/`)

Contiene gli script dimostrativi ed errori comuni di API02 (`coercion.py`, `pydantic_standalone.py`, `untyped_param.py`, `wrong_route_order.py`). Esempio: `uv run python demo/pydantic_standalone.py`.
