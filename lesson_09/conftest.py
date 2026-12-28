import os

import pytest
from sqlalchemy import create_engine

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:1970gara@localhost:5432/QA",
)


@pytest.fixture(scope="session")
def engine():
    return create_engine(DB_URL)
