# Cineteca API: codice della lezione API05

Server FastAPI con Pydantic v2 a fondo: `Settings`, `PATCH`, `update_schema` e validatori (fine API05).
Confronto con la lezione precedente: `git diff api04b api05`.

## Progetto Cineteca (in radice)

- `database.py`: `Settings(BaseSettings)` legge i campi del `.env` e crea `engine`.
- `models.py`: modelli ORM della cineteca.
- `cineteca_api.py`: API FastAPI con schemi annidati, `PATCH` e validatori.
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev cineteca_api.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli script dimostrativi su Pydantic v2 (`settings_demo.py`, `field_validators.py`, `model_validators.py`, `exclude_unset.py`, ecc.). Eseguili dalla radice con `uv run python demo/<script>.py`.
