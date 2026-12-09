from sqlalchemy import text
from sqlalchemy.engine import Engine

def check_database_connection(engine: Engine) -> bool:
    """
    Check whether PostgreSQL is reachable.
    """

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return True

    except Exception:
        return False