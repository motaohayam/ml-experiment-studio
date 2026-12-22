
import pytest

from src.metrics import (
    calculate_average,
    validate_percentage,
    validate_experiment_metrics,
    get_best_experiment,
)


# Average calculations

def test_calculate_average():
    assert calculate_average([80, 90, 100]) == 90


def test_calculate_average_ignores_missing_values():
    assert calculate_average([80, None, 100]) == 90


def test_calculate_average_returns_none_for_empty_values():
    assert calculate_average([]) is None


def test_calculate_average_returns_none_when_all_values_are_missing():
    assert calculate_average([None, None]) is None


# Percentage validation

def test_validate_percentage_accepts_valid_value():
    assert validate_percentage(95.5) is None


def test_validate_percentage_accepts_zero_and_one_hundred():
    assert validate_percentage(0) is None
    assert validate_percentage(100) is None


def test_validate_percentage_accepts_missing_value():
    assert validate_percentage(None) is None


def test_validate_percentage_rejects_values_above_one_hundred():
    with pytest.raises(ValueError):
        validate_percentage(105)


def test_validate_percentage_rejects_negative_values():
    with pytest.raises(ValueError):
        validate_percentage(-5)


def test_validate_percentage_rejects_non_numeric_values():
    with pytest.raises(TypeError):
        validate_percentage("95")


# Experiment metric validation

def test_validate_experiment_metrics_accepts_valid_experiment():
    experiment = {
        "accuracy": 95.0,
        "precision": 94.0,
        "recall": 93.0,
        "f1_score": 93.5,
    }

    assert validate_experiment_metrics(experiment) is None


def test_validate_experiment_metrics_rejects_invalid_metric():
    experiment = {
        "accuracy": 105,
        "precision": 94.0,
        "recall": 93.0,
        "f1_score": 93.5,
    }

    with pytest.raises(ValueError):
        validate_experiment_metrics(experiment)


# Best experiment selection

def test_get_best_experiment():
    experiments = [
        {"name": "Model A", "accuracy": 90.0},
        {"name": "Model B", "accuracy": 95.0},
        {"name": "Model C", "accuracy": 92.0},
    ]

    result = get_best_experiment(experiments)

    assert result["name"] == "Model B"


def test_get_best_experiment_ignores_missing_values():
    experiments = [
        {"name": "Model A", "accuracy": None},
        {"name": "Model B", "accuracy": 95.0},
    ]

    result = get_best_experiment(experiments)

    assert result["name"] == "Model B"


def test_get_best_experiment_returns_none_when_no_valid_values():
    experiments = [
        {"name": "Model A", "accuracy": None},
        {"name": "Model B", "accuracy": None},
    ]

    assert get_best_experiment(experiments) is None


def test_get_best_experiment_supports_other_metrics():
    experiments = [
        {"name": "Model A", "f1_score": 90.0},
        {"name": "Model B", "f1_score": 95.0},
    ]

    result = get_best_experiment(experiments, metric="f1_score")

    assert result["name"] == "Model B"
