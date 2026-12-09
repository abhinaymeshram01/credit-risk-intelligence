import pandas as pd

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate the five engineered features used during model training.
    """

    df = df.copy()

    payment_status_columns = [
        "PAY_0",
        "PAY_2",
        "PAY_3",
        "PAY_4",
        "PAY_5",
        "PAY_6",
    ]

    bill_columns = [
        "BILL_AMT1",
        "BILL_AMT2",
        "BILL_AMT3",
        "BILL_AMT4",
        "BILL_AMT5",
        "BILL_AMT6",
    ]

    # Number of months with delayed payments
    df["DELAY_MONTHS_COUNT"] = (
        df[payment_status_columns] > 0
    ).sum(axis=1)

    # Maximum positive repayment delay
    df["MAX_DELAY_MONTHS"] = (
        df[payment_status_columns]
        .clip(lower=0)
        .max(axis=1)
    )

    # September statement balance / credit limit
    df["BILL_UTILIZATION_SEP"] = (
        df["BILL_AMT1"] / df["LIMIT_BAL"]
    )

    # Difference between September and April bills
    df["BILL_TREND"] = (
        df["BILL_AMT1"] - df["BILL_AMT6"]
    )

    # Average absolute month-to-month bill change
    bill_changes = df[bill_columns].diff(axis=1).abs()

    df["AVG_MONTHLY_BILL_CHANGE"] = (
        bill_changes.mean(axis=1)
    )

    return df