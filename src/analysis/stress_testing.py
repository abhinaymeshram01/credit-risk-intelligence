from dataclasses import dataclass
import pandas as pd

@dataclass
class StressScenario:
    """
    Configuration for a hypothetical credit risk scenario.
    """
    scenario_name: str
    default_rate_increase: float
    lgd_rate: float
    balance_increase: float = 0.0

def calculate_stressed_default_rate(baseline_default_rate: float,scenario: StressScenario) -> float:
    """
    Calculate the hypothetical stressed default rate.
    baseline_default_rate must be expressed as a decimal.
    Example: 0.2212 represents 22.12%.
    """
    if not 0 <= baseline_default_rate <= 1:
        raise ValueError(
            "Baseline default rate must be between 0 and 1."
        )

    if scenario.default_rate_increase < 0:
        raise ValueError(
            "Default rate increase cannot be negative."
        )

    stressed_rate = (
        baseline_default_rate *
        (1 + scenario.default_rate_increase)
    )

    if stressed_rate > 1:
        raise ValueError(
            "Stressed default rate cannot exceed 100%. "
            "Review the scenario assumptions."
        )

    return round(stressed_rate, 4)


def calculate_stressed_exposure(baseline_exposure: float,scenario: StressScenario) -> float:
    """
    Calculate hypothetical stressed outstanding exposure.
    baseline_exposure:
        Historical total statement balance.
    balance_increase:
        Assumed relative increase in outstanding balance.
    """
    if baseline_exposure < 0:
        raise ValueError(
            "Baseline exposure cannot be negative."
        )
    if scenario.balance_increase < 0:
        raise ValueError(
            "Balance increase cannot be negative."
        )
    stressed_exposure = (
        baseline_exposure *
        (1 + scenario.balance_increase)
    )
    return round(stressed_exposure, 2)


def calculate_expected_loss(
    probability_of_default: float,
    exposure_at_default: float,
    loss_given_default: float
) -> float:
    """
    Calculate simplified expected credit loss.
    All rates must be decimals between 0 and 1.
    Note:
    This is a simplified scenario calculation,
    not a regulatory ECL model.
    """
    if not 0 <= probability_of_default <= 1:
        raise ValueError("PD must be between 0 and 1.")
    if not 0 <= loss_given_default <= 1:
        raise ValueError("LGD must be between 0 and 1.")
    if exposure_at_default < 0:
        raise ValueError("EAD cannot be negative.")
    expected_loss = (
        probability_of_default *
        exposure_at_default *
        loss_given_default
    )
    return round(expected_loss, 2)


def run_stress_scenario(
    baseline_default_rate: float,
    baseline_exposure: float,
    scenario: StressScenario
) -> dict:
    """
    Run a hypothetical credit risk sensitivity scenario.
    """

    if not 0 <= scenario.lgd_rate <= 1:
        raise ValueError("LGD must be between 0 and 1.")

    # Calculate stressed default rate
    stressed_pd = calculate_stressed_default_rate(
        baseline_default_rate,
        scenario
    )

    # Calculate stressed exposure
    stressed_exposure = calculate_stressed_exposure(
        baseline_exposure,
        scenario
    )

    # Calculate hypothetical expected loss
    stressed_loss = calculate_expected_loss(
        probability_of_default=stressed_pd,
        exposure_at_default=stressed_exposure,
        loss_given_default=scenario.lgd_rate
    )

    return {
        "scenario_name": scenario.scenario_name,
        "baseline_default_rate": baseline_default_rate,
        "stressed_default_rate": stressed_pd,
        "baseline_exposure": baseline_exposure,
        "stressed_exposure": stressed_exposure,
        "lgd_rate": scenario.lgd_rate,
        "stressed_expected_loss": stressed_loss
    }

def compare_stress_scenarios(
    baseline_default_rate: float,
    baseline_exposure: float,
    scenarios: list[StressScenario]
) -> pd.DataFrame:
    """
    Compare multiple hypothetical stress scenarios.
    """

    results = []

    for scenario in scenarios:

        result = run_stress_scenario(
            baseline_default_rate=baseline_default_rate,
            baseline_exposure=baseline_exposure,
            scenario=scenario
        )

        results.append(result)

    return pd.DataFrame(results)


def calculate_loss_increase(
    baseline_expected_loss: float,
    stressed_expected_loss: float
) -> dict:
    """
    Compare baseline and stressed expected loss.
    """

    if baseline_expected_loss < 0 or stressed_expected_loss < 0:
        raise ValueError("Expected loss cannot be negative.")

    if baseline_expected_loss == 0:
        raise ValueError(
            "Baseline expected loss cannot be zero "
            "when calculating percentage increase."
        )

    loss_difference = (
        stressed_expected_loss - baseline_expected_loss
    )

    percentage_increase = (
        loss_difference / baseline_expected_loss
    ) * 100

    return {
        "baseline_expected_loss": round(baseline_expected_loss, 2),
        "stressed_expected_loss": round(stressed_expected_loss, 2),
        "loss_difference": round(loss_difference, 2),
        "percentage_increase": round(percentage_increase, 2)
    }