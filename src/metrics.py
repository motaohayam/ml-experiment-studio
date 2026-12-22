
from typing import Any


# Metrics that should be expressed as percentages (0–100).
PERCENTAGE_METRICS = (
    "accuracy",
    "precision",
    "recall",
    "f1_score",
)


def calculate_average(
    values: list[float | int | None],
) -> float | None:
    """Calculate the average of available numeric values.

    Ignore missing values. Return None if no valid values exist.
    """
    valid_values = [
        float(value)
        for value in values
        if value is not None
    ]

    if not valid_values:
        return None

    return sum(valid_values) / len(valid_values)


def validate_percentage(
    value: float | int | None,
    metric_name: str = "Metric",
) -> None:
    """Validate that a percentage metric is between 0 and 100."""
    if value is None:
        return

    if not isinstance(value, (int, float)):
        raise TypeError(f"{metric_name} must be numeric.")

    if not 0 <= value <= 100:
        raise ValueError(
            f"{metric_name} must be between 0 and 100."
        )


def validate_experiment_metrics(
    experiment: dict[str, Any],
) -> None:
    """Validate percentage metrics in an experiment."""
    for metric in PERCENTAGE_METRICS:
        validate_percentage(
            experiment.get(metric),
            metric.replace("_", " ").title(),
        )


def get_best_experiment(
    experiments: list[dict[str, Any]],
    metric: str = "accuracy",
) -> dict[str, Any] | None:
    """Return the experiment with the highest value for a metric.

    Experiments with missing metric values are ignored.
    """
    valid_experiments = [
        experiment
        for experiment in experiments
        if experiment.get(metric) is not None
    ]

    if not valid_experiments:
        return None

    return max(
        valid_experiments,
        key=lambda experiment: experiment[metric],
    )
