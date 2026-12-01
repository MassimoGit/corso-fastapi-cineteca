# Cineteca API: codice dell'appendice API10X

Appendice sugli aspetti avanzati di sicurezza, hashing Argon2, HMAC e protezioni applicative (API10X).
Confronto con la lezione precedente: `git diff api10 appendice-api10x`.

## Progetto Cineteca (in radice)

- `sql/cineteca.sql`, `.env.example`, `pyproject.toml`, `uv.lock`.

Avvio rapido:

```bash
uv sync
uv run python demo/argon2_hashing.py
```

## Configurazione del database

Copia `.env.example` in `.env` e imposta i sei campi del tuo database PostgreSQL (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_SSLMODE`). I dati di partenza sono in `sql/cineteca.sql`.

## Script di esempio (`demo/`)

Contiene gli script dimostrativi indipendenti dell'appendice API10X (`argon2_hashing.py`, `bola_demo.py`, `hmac_by_hand.py`, `mass_assignment_demo.py`, ecc.). Eseguili con `uv run python demo/<script>.py`.
