# Cineteca API: codice della lezione API04B

Server FastAPI della cineteca collegato a PostgreSQL tramite SQLAlchemy ORM e `Session` (fine API04B).
Confronto con la lezione precedente: `git diff api04a api04b`.

## Progetto Cineteca (in radice)

- `database.py`: costruisce `URL.create(...)` dai sei campi `DB_*` del `.env` e crea l'`engine`.
- `models.py`: definisce `Base`, `Room` e `Movie` nello schema `cineteca`.
- `cineteca_api.py`: l'API FastAPI completa con tutti gli endpoint CRUD su PostgreSQL.
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run fastapi dev cineteca_api.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli script standalone su metodi di lettura e filtri (`read_methods.py`, `where_examples.py`, `none_comparison.py`, `bool_expression.py`) ed errori comuni (`wrong_execute.py`, `no_refresh.py`). Esempio: `uv run python demo/where_examples.py`.
