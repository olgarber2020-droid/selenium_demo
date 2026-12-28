import os

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:1970gara@localhost:5432/postgres",
)
