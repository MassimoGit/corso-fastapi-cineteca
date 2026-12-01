# Cineteca API: codice della lezione API06

Applicazione FastAPI strutturata a livelli con router, dipendenze (`Depends`) e servizi (fine API06).
Confronto con la lezione precedente: `git diff api05 api06`.

## Progetto Cineteca (in radice)

- `app/`: il progetto vero della cineteca (`main.py`, `database.py`, `models.py`, `schemas.py`, `dependencies.py`, `errors.py`, `routers/`, `services/`, `data/`).
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev app/main.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli esempi su `Depends`, router e `circular_demo/`. Eseguili dalla radice con `uv run python demo/<script>.py`.
