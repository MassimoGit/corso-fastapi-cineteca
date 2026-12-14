# Cineteca API: codice della lezione API07B

Applicazione FastAPI con relazioni ORM, `join`, caricamento eager e `selectinload` (fine API07B).
Confronto con la lezione precedente: `git diff api07a api07b`.

## Progetto Cineteca (in radice)

- `app/`: il progetto vero della cineteca (`main.py`, `database.py`, `models/`, `schemas/`, `dependencies.py`, `errors.py`, `routers/`, `services/`, `data/`).
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev app/main.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli esempi della Parte 1 su `join`, `group_by` e tabelle ponte (`join_rows.py`, `cast_query.py`, `group_count.py`, `two_names.py`, `join_without_fk.py`). Eseguili dalla radice con `uv run python demo/<script>.py`. Le funzioni sulle `relationship` della Parte 2 stanno invece direttamente nel livello dati (`app/data/movies.py` e `app/data/directors.py`).
