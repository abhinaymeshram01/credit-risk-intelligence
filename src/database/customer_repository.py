import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

def get_all_customers(engine: Engine) -> pd.DataFrame:
    """
    Retrieve all customer records from PostgreSQL.
    """

    query = text("""
        SELECT *
        FROM credit_customers
        ORDER BY customer_id
    """)

    with engine.connect() as connection:
        df = pd.read_sql(query, connection)

    return df

def get_customer_by_id(
    engine: Engine,
    customer_id: int
) -> pd.DataFrame:
    """
    Retrieve a customer using the database row ID.
    """

    query = text("""
        SELECT *
        FROM credit_customers
        WHERE customer_id = :customer_id
    """)

    with engine.connect() as connection:
        df = pd.read_sql(
            query,
            connection,
            params={"customer_id": customer_id}
        )

    return df