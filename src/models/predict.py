import joblib
import numpy as np
import pandas as pd
from xgboost import XGBClassifier
from pathlib import Path
from src.features.engineering import engineer_features

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = PROJECT_ROOT / "models"

preprocessor = joblib.load(MODEL_DIR / "credit_risk_preprocessor.pkl")
xgb_model = XGBClassifier()
xgb_model.load_model(MODEL_DIR / "credit_risk_xgboost.json")
sigmoid_calibrator = joblib.load(MODEL_DIR / "credit_risk_sigmoid_calibrator.pkl")

# Illustrative risk bands — not bank-approved thresholds
LOW_RISK_THRESHOLD = 0.30
HIGH_RISK_THRESHOLD = 0.60

def assign_risk_category(probability: float) -> str:
    """
    Assign an illustrative risk category.
    """

    if not 0 <= probability <= 1:
        raise ValueError("Probability must be between 0 and 1.")

    if probability < LOW_RISK_THRESHOLD:
        return "Low"

    if probability < HIGH_RISK_THRESHOLD:
        return "Moderate"

    return "High"

def predict_default(customer_data: pd.DataFrame) -> pd.DataFrame:
    """
    Generate calibrated default probabilities for customers.
    """

    # Generate the five engineered features
    engineered_data = engineer_features(customer_data)

    # Preserve the exact feature order used during training
    expected_columns = list(preprocessor.feature_names_in_)

    missing_columns = [
        col for col in expected_columns
        if col not in engineered_data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required features: {missing_columns}"
        )

    model_input = engineered_data[expected_columns]

    # Apply the saved preprocessing pipeline
    processed_data = preprocessor.transform(model_input)

    # Generate raw XGBoost probabilities
    raw_probabilities = xgb_model.predict_proba(
        processed_data
    )[:, 1]

    # Convert probabilities into logits
    eps = 1e-7

    clipped_probabilities = np.clip(
        raw_probabilities,
        eps,
        1 - eps
    )

    logits = np.log(
        clipped_probabilities /
        (1 - clipped_probabilities)
    )

    # Apply sigmoid calibration
    calibrated_probabilities = (
        sigmoid_calibrator.predict_proba(
            logits.reshape(-1, 1)
        )[:, 1]
    )

    risk_categories = [
        assign_risk_category(probability)
        for probability in calibrated_probabilities
    ]

    return pd.DataFrame({
        "DEFAULT_PROBABILITY": calibrated_probabilities,
        "RISK_CATEGORY": risk_categories
    })