# Cineteca API: codice della lezione API08

Applicazione FastAPI con migrazioni di schema gestite tramite Alembic (fine API08).
Confronto con la lezione precedente: `git diff api07b api08`.

## Progetto Cineteca (in radice)

- `app/`: il progetto reale della cineteca.
- `migrations/` e `alembic.ini`: configurazione e versioni delle migration Alembic.
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev app/main.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli script dimostrativi su Alembic e confronto DDL (`check_rooms.py`, `check_version.py`, `ddl_*.py`). Eseguili dalla radice con `uv run python demo/<script>.py`.
