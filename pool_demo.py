"""Il pool: l'engine tiene aperte le connections e le riusa."""

from sqlalchemy import create_engine, text

from db_url import make_url

engine = create_engine(make_url())
print("all'inizio:", engine.pool.status())

with engine.connect() as conn:
    first_pid = conn.execute(text("SELECT pg_backend_pid()")).scalar()
    print("dentro il primo blocco:", engine.pool.status())

print("dopo il primo blocco:", engine.pool.status())

with engine.connect() as conn:
    second_pid = conn.execute(text("SELECT pg_backend_pid()")).scalar()

print("stesso processo sul server:", first_pid == second_pid)
