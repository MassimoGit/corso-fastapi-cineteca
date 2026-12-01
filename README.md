# Cineteca API: codice della lezione API11

Applicazione FastAPI finale con `async`/`await`, streaming e `lifespan` (fine API11).
Confronto con la lezione precedente: `git diff api10 api11`.

## Progetto Cineteca (in radice)

- `app/`: il progetto reale completo della cineteca.
- `migrations/`, `tests/`, `alembic.ini`, `pytest.ini`, `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev app/main.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli script standalone su `async`/`await`, streaming e `lifespan` (`async_for_demo.py`, `lifespan_demo.py`, `stream_block_demo.py`, ecc.). Eseguili con `uv run python demo/<script>.py`.
