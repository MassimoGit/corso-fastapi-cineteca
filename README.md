# Cineteca API: codice della lezione API10

Applicazione FastAPI con sicurezza essenziale, autenticazione e test (fine API10).
Confronto con la lezione precedente: `git diff api09 api10`.

## Progetto Cineteca (in radice)

- `app/`: il progetto reale della cineteca.
- `migrations/` e `tests/`: migration Alembic e test suite (`uv run pytest`).
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev app/main.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`tests_demo/`)

Contiene gli esempi didattici di sicurezza (`tests_demo/`), separati dai test reali in `tests/`.
