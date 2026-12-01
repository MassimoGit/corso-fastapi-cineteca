# Cineteca API: codice della lezione API04A

Connessione a PostgreSQL con SQLAlchemy Core e `URL.create()` dai sei campi `DB_*` nel `.env` (fine API04A).
Confronto con la lezione precedente: `git diff api03 api04a`.

## Progetto Cineteca (in radice)

- `db_url.py`: modulo condiviso con `make_url()` che legge i campi `DB_*` dal `.env`.
- `sql/cineteca.sql`: script SQL con lo schema `cineteca` e i dati iniziali.
- `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run python demo/first_connection.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene tutti gli script dimostrativi di SQLAlchemy Core e gestione `.env` (`check_env.py`, `first_connection.py`, `pool_demo.py`, `search_path_modes.py`, ecc.). Eseguili dalla radice con `uv run python demo/<script>.py`.
