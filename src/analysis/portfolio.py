import pandas as pd
import numpy as np

def calculate_default_rate(df: pd.DataFrame) -> float:
    """
    Calculate the percentage of customers who defaulted.

    DEFAULT:
        0 = Non-default
        1 = Default
    """

    if "DEFAULT" not in df.columns:
        raise ValueError("DEFAULT column is missing.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    default_rate = df["DEFAULT"].mean() * 100

    return round(default_rate, 2)

def calculate_total_credit_limit(df: pd.DataFrame) -> float:
    """
    Calculate the total credit limit across all customers.
    """

    if "LIMIT_BAL" not in df.columns:
        raise ValueError("LIMIT_BAL column is missing.")

    return round(df["LIMIT_BAL"].sum(), 2)

def calculate_total_outstanding_balance(df: pd.DataFrame) -> float:
    """
    Calculate total outstanding statement balance
    using the latest available statement (September).

    BILL_AMT1 = September 2005 statement balance.
    """

    if "BILL_AMT1" not in df.columns:
        raise ValueError("BILL_AMT1 column is missing.")

    return round(df["BILL_AMT1"].sum(), 2)

def calculate_defaulted_exposure(df: pd.DataFrame) -> float:
    """
    Calculate total September statement balance
    for customers who defaulted.

    DEFAULT = 1 means default.
    """

    required_columns = ["DEFAULT", "BILL_AMT1"]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    defaulted_customers = df[df["DEFAULT"] == 1]

    defaulted_exposure = defaulted_customers["BILL_AMT1"].sum()

    return round(defaulted_exposure, 2)

def calculate_non_defaulted_exposure(df: pd.DataFrame) -> float:
    """
    Calculate total September statement balance
    for customers who did not default.

    DEFAULT = 0 means non-default.
    """

    required_columns = ["DEFAULT", "BILL_AMT1"]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    non_defaulted_customers = df[df["DEFAULT"] == 0]

    non_defaulted_exposure = (
        non_defaulted_customers["BILL_AMT1"].sum()
    )

    return round(non_defaulted_exposure, 2)

def calculate_exposure_distribution(df: pd.DataFrame) -> dict:
    """
    Calculate the percentage distribution of
    September statement balances by default status.
    """

    required_columns = ["DEFAULT", "BILL_AMT1"]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    total_exposure = df["BILL_AMT1"].sum()

    if total_exposure == 0:
        raise ValueError("Total portfolio exposure is zero.")

    defaulted_exposure = df.loc[
        df["DEFAULT"] == 1, "BILL_AMT1"
    ].sum()

    non_defaulted_exposure = df.loc[
        df["DEFAULT"] == 0, "BILL_AMT1"
    ].sum()

    return {
        "defaulted_exposure_share": round(
            defaulted_exposure / total_exposure * 100, 2
        ),
        "non_defaulted_exposure_share": round(
            non_defaulted_exposure / total_exposure * 100, 2
        )
    }

def calculate_delay_risk_segments(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate customer count and default rate
    for each repayment-delay frequency segment.
    """

    required_columns = ["DELAY_MONTHS_COUNT", "DEFAULT"]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    risk_segments = (
        df.groupby("DELAY_MONTHS_COUNT")
        .agg(
            CUSTOMER_COUNT=("DEFAULT", "size"),
            DEFAULTED_CUSTOMERS=("DEFAULT", "sum"),
            DEFAULT_RATE=("DEFAULT", "mean")
        )
        .reset_index()
    )

    risk_segments["DEFAULT_RATE"] = (
        risk_segments["DEFAULT_RATE"] * 100
    ).round(2)

    risk_segments["CUSTOMER_SHARE"] = (
        risk_segments["CUSTOMER_COUNT"] / len(df) * 100
    ).round(2)

    return risk_segments

def calculate_utilization_risk_segments(df: pd.DataFrame) -> pd.DataFrame:
    """
    Segment customers by September statement balance
    relative to their assigned credit limit.
    """

    required_columns = [
        "BILL_UTILIZATION_SEP",
        "DEFAULT"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    conditions = [
        df["BILL_UTILIZATION_SEP"] < 0,
        (df["BILL_UTILIZATION_SEP"] >= 0) &
        (df["BILL_UTILIZATION_SEP"] < 0.30),
        (df["BILL_UTILIZATION_SEP"] >= 0.30) &
        (df["BILL_UTILIZATION_SEP"] < 0.60),
        (df["BILL_UTILIZATION_SEP"] >= 0.60) &
        (df["BILL_UTILIZATION_SEP"] <= 1.00),
        df["BILL_UTILIZATION_SEP"] > 1.00
    ]

    labels = [
        "Negative Balance",
        "0-30%",
        "30-60%",
        "60-100%",
        "Above 100%"
    ]

    df = df.copy()

    df["UTILIZATION_SEGMENT"] = np.select(
        conditions,
        labels,
        default="Unknown"
    )

    risk_segments = (
        df.groupby("UTILIZATION_SEGMENT", observed=False)
        .agg(
            CUSTOMER_COUNT=("DEFAULT", "size"),
            DEFAULTED_CUSTOMERS=("DEFAULT", "sum"),
            DEFAULT_RATE=("DEFAULT", "mean")
        )
        .reset_index()
    )

    risk_segments["DEFAULT_RATE"] = (
        risk_segments["DEFAULT_RATE"] * 100
    ).round(2)

    risk_segments["CUSTOMER_SHARE"] = (
        risk_segments["CUSTOMER_COUNT"] / len(df) * 100
    ).round(2)

    return risk_segments

def generate_portfolio_summary(df: pd.DataFrame) -> dict:
    """
    Generate a summary of key portfolio risk metrics.
    """

    summary = {
        "total_customers": len(df),
        "default_rate": calculate_default_rate(df),
        "total_credit_limit": calculate_total_credit_limit(df),
        "total_outstanding_balance": (
            calculate_total_outstanding_balance(df)
        ),
        "defaulted_exposure": (
            calculate_defaulted_exposure(df)
        ),
        "non_defaulted_exposure": (
            calculate_non_defaulted_exposure(df)
        ),
        "exposure_distribution": (
            calculate_exposure_distribution(df)
        )
    }
    return summary