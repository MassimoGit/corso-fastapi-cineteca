# Cineteca API: codice della lezione API03

Server FastAPI della cineteca con risposte, status code ed errori (fine API03).
Confronto con la lezione precedente: `git diff api02 api03`.

## Progetto Cineteca (in radice)

- `cineteca_api.py`: l'applicazione FastAPI reale con `response_model`, `status_code`, `HTTPException` e il formato 422 del corso.
- `pyproject.toml` e `uv.lock`: dipendenze gestite con `uv`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev cineteca_api.py
```

## Script di esempio (`demo/`)

Contiene gli esempi sugli errori e le varianti sperimentali di API03 (`cineteca_errors.py`, `delete_with_body.py`, `leaking_fields.py`, `response_mismatch.py`, `return_instead_of_raise.py`, `server_bug.py`, `wrong_handler.py`). Esempio: `uv run fastapi dev demo/cineteca_errors.py`.
