# Cineteca API: codice della lezione API09

Applicazione FastAPI con suite di test automatizzati in `pytest` (fine API09).
Confronto con la lezione precedente: `git diff api08 api09`.

## Progetto Cineteca (in radice)

- `app/`: il progetto reale della cineteca.
- `tests/` e `pytest.ini`: la test suite vera del progetto (`uv run pytest`).
- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run pytest
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`tests_demo/` e `tests_wrong/`)

Contiene i test didattici dimostrativi (`tests_demo/`) e gli esempi di test sbagliati (`tests_wrong/`), separati dai test reali in `tests/`.
