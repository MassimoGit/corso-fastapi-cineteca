# Cineteca API: codice dell'appendice API07X

Server FastAPI e script degli esempi come sono alla fine dell'appendice API07X del corso.
Ogni branch è una lezione: `git diff api04b api05` mostra cosa cambia fra due lezioni.

```bash
uv sync
```

Dalla lezione API04A serve un file `.env` (modello in `.env.example`) con i campi `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME` e `DB_SSLMODE`; i dati di partenza sono in `sql/cineteca.sql`.
