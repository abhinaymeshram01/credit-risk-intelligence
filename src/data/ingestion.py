from pathlib import Path
import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "credit_default_cleaned.csv"
)

COLUMN_MAPPING = {
    "LIMIT_BAL": "limit_bal",
    "SEX": "sex",
    "EDUCATION": "education",
    "MARRIAGE": "marriage",
    "AGE": "age",
    "PAY_0": "pay_0",
    "PAY_2": "pay_2",
    "PAY_3": "pay_3",
    "PAY_4": "pay_4",
    "PAY_5": "pay_5",
    "PAY_6": "pay_6",
    "BILL_AMT1": "bill_amt1",
    "BILL_AMT2": "bill_amt2",
    "BILL_AMT3": "bill_amt3",
    "BILL_AMT4": "bill_amt4",
    "BILL_AMT5": "bill_amt5",
    "BILL_AMT6": "bill_amt6",
    "PAY_AMT1": "pay_amt1",
    "PAY_AMT2": "pay_amt2",
    "PAY_AMT3": "pay_amt3",
    "PAY_AMT4": "pay_amt4",
    "PAY_AMT5": "pay_amt5",
    "PAY_AMT6": "pay_amt6",
    "DEFAULT": "default_next_month",
}

def load_credit_data(engine: Engine) -> int:
    """
    Load cleaned credit data into PostgreSQL.
    Returns the number of inserted records.
    """

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    df = df.rename(columns=COLUMN_MAPPING)

    with engine.connect() as connection:
        existing_records = connection.execute(
            text("SELECT COUNT(*) FROM credit_customers")
        ).scalar_one()

    if existing_records > 0:
        raise RuntimeError(
            "The credit_customers table already contains records. "
            "Ingestion cancelled to prevent duplicate loading."
        )

    df.to_sql(
        name="credit_customers",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=1000,
        method="multi",
    )

    return len(df)