# Cineteca API: codice dell'appendice API10Y

Appendice su password hashing, login e token JWT integrati nella cineteca (API10Y).
Confronto con la lezione precedente: `git diff api10 appendice-api10y`.

## Progetto Cineteca (in radice)

- `app/`: il progetto reale con `security.py`, `routers/`, `services/` e modelli aggiornati.
- `migrations/`, `tests/`, `alembic.ini`, `pytest.ini`, `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev app/main.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli esempi standalone su JWT (`jwt_anatomy.py`, `jwt_attacks.py`, `jwt_claims.py`). Eseguili con `uv run python demo/<script>.py`.
