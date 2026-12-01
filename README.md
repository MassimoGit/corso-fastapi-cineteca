# Cineteca API: codice della lezione API01

Primo server FastAPI della cineteca alla fine della lezione API01.
Confronto con la lezione precedente: `git log --oneline`.

## Progetto Cineteca (in radice)

- `cineteca_api.py`: l'applicazione FastAPI reale della lezione.
- `pyproject.toml` e `uv.lock`: dipendenze gestite con `uv`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev cineteca_api.py
```

## Script di esempio (`demo/`)

Contiene i file dimostrativi della lezione (`first_app.py`, `show_routes.py`, `without_decorator.py`). Esempio: `uv run python demo/show_routes.py`.
