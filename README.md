# Cineteca API: codice dell'appendice API07X

Appendice su pool di connessioni, timeout, worker e `pool_pre_ping` (API07X).
Confronto con la lezione precedente: `git diff api07b appendice-api07x`.

## Progetto Cineteca (in radice)

- `app/`: versione con parametri del pool configurabili da `.env`.
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev app/main.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli script di test e dimostrazione su pool e concorrenza (`pool_limit.py`, `pool_pre_ping.py`, `pool_reuse.py`, `slow_app.py`, `workers_app.py`, ecc.). Eseguili dalla radice con `uv run python demo/<script>.py`.
