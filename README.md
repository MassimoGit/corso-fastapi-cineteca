# Cineteca API: codice dell'appendice API04X

Appendice facoltativa sul SQL scritto a mano con `text()` e parametri (API04X).
Confronto con la lezione precedente: `git diff api04a appendice-api04x`.

## Progetto Cineteca (in radice)

- `db_url.py`: modulo condiviso con `make_url()` che legge i campi `DB_*` dal `.env`.
- `sql/cineteca.sql`: script SQL con lo schema `cineteca` e i dati iniziali.
- `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run python demo/list_rooms.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli esempi su `text()`, `engine.begin()`, `RETURNING`, `executemany` e parametri. Eseguili dalla radice con `uv run python demo/<script>.py`.
