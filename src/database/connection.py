import os
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_database_engine() -> Engine:
    """
    Create and return a PostgreSQL database engine.
    """

    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is not configured.")

    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True
    )

    return engine