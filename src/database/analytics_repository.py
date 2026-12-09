import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

def get_portfolio_metrics(engine: Engine) -> dict:
    """
    Retrieve high-level portfolio metrics from PostgreSQL.
    """

    query = text("""
        SELECT
            COUNT(*) AS total_customers,

            ROUND(
                AVG(default_next_month::NUMERIC) * 100, 2
            ) AS default_rate,

            ROUND(
                SUM(limit_bal), 2
            ) AS total_credit_limit,

            ROUND(
                SUM(bill_amt1), 2
            ) AS total_outstanding_balance,

            COUNT(*) FILTER (
                WHERE default_next_month = 1
            ) AS defaulted_customers

        FROM credit_customers;
    """)

    with engine.connect() as connection:
        result = connection.execute(query).mappings().one()

    return dict(result)

def get_default_rate_by_delay(
    engine: Engine
) -> pd.DataFrame:
    """
    Calculate default rates by repayment delay status.
    """

    query = text("""
        SELECT
            pay_0,
            COUNT(*) AS customer_count,

            ROUND(
                AVG(default_next_month::NUMERIC) * 100, 2
            ) AS default_rate

        FROM credit_customers

        GROUP BY pay_0
        ORDER BY pay_0;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)


def get_default_rate_by_delay_count(
    engine: Engine
) -> pd.DataFrame:
    """
    Calculate default rates by number of delayed-payment months.
    """

    query = text("""
        SELECT
            (
                (pay_0 > 0)::INTEGER +
                (pay_2 > 0)::INTEGER +
                (pay_3 > 0)::INTEGER +
                (pay_4 > 0)::INTEGER +
                (pay_5 > 0)::INTEGER +
                (pay_6 > 0)::INTEGER
            ) AS delay_months_count,

            COUNT(*) AS customer_count,

            ROUND(
                AVG(default_next_month::NUMERIC) * 100, 2
            ) AS default_rate

        FROM credit_customers

        GROUP BY delay_months_count
        ORDER BY delay_months_count;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)

def get_default_rate_by_utilization(
    engine: Engine
) -> pd.DataFrame:
    """
    Calculate default rates by September credit utilization.
    """

    query = text("""
        WITH customer_utilization AS (
            SELECT
                default_next_month,
                bill_amt1 / NULLIF(limit_bal, 0) AS utilization
            FROM credit_customers
        ),

        utilization_segments AS (
            SELECT
                CASE
                    WHEN utilization < 0 THEN 'Negative'
                    WHEN utilization <= 0.30 THEN '0-30%'
                    WHEN utilization <= 0.60 THEN '30-60%'
                    WHEN utilization <= 1.00 THEN '60-100%'
                    ELSE '>100%'
                END AS utilization_group,

                default_next_month

            FROM customer_utilization
        )

        SELECT
            utilization_group,
            COUNT(*) AS customer_count,

            ROUND(
                AVG(default_next_month::NUMERIC) * 100, 2
            ) AS default_rate

        FROM utilization_segments

        GROUP BY utilization_group

        ORDER BY
            CASE utilization_group
                WHEN 'Negative' THEN 1
                WHEN '0-30%' THEN 2
                WHEN '30-60%' THEN 3
                WHEN '60-100%' THEN 4
                WHEN '>100%' THEN 5
            END;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)