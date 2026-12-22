
from typing import Any

from src import database
from src.metrics import (
    calculate_average,
    validate_experiment_metrics,
)


# --------------------------------------------------
# EXPERIMENT CRUD OPERATIONS
# --------------------------------------------------

def create_experiment(experiment: dict[str, Any]) -> int:
    """Validate and save a new experiment."""
    validate_experiment_metrics(experiment)
    return database.add_experiment(experiment)


def list_experiments() -> list[dict[str, Any]]:
    """Return all experiments, newest first."""
    return database.get_experiments()


def get_experiment_by_id(
    experiment_id: int,
) -> dict[str, Any] | None:
    """Retrieve one experiment by its database ID."""
    return database.get_experiment(experiment_id)


def edit_experiment(
    experiment_id: int,
    experiment: dict[str, Any],
) -> bool:
    """Validate and update an existing experiment."""
    validate_experiment_metrics(experiment)
    return database.update_experiment(
        experiment_id,
        experiment,
    )


def remove_experiment(experiment_id: int) -> bool:
    """Delete an experiment by its database ID."""
    return database.delete_experiment(experiment_id)


# --------------------------------------------------
# EXPERIMENT FILTERING
# --------------------------------------------------

def filter_experiments(
    experiments: list[dict[str, Any]],
    statuses: list[str] | None = None,
    model_types: list[str] | None = None,
    datasets: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Filter experiments by status, model type, and dataset.

    A None filter means that dimension is unrestricted.
    An empty list means that no values are selected.
    """
    filtered = experiments

    if statuses is not None:
        filtered = [
            experiment
            for experiment in filtered
            if experiment.get("status") in statuses
        ]

    if model_types is not None:
        filtered = [
            experiment
            for experiment in filtered
            if experiment.get("model_type") in model_types
        ]

    if datasets is not None:
        filtered = [
            experiment
            for experiment in filtered
            if experiment.get("dataset") in datasets
        ]

    return filtered


# --------------------------------------------------
# EXPERIMENT SUMMARIES
# --------------------------------------------------

def summarize_experiments(
    experiments: list[dict[str, Any]],
) -> dict[str, Any]:
    """Calculate overview statistics for a collection of experiments.

    Average performance metrics and training time are calculated
    using completed experiments only.
    """
    completed = [
        experiment
        for experiment in experiments
        if experiment.get("status") == "Completed"
    ]

    return {
        "total_experiments": len(experiments),
        "completed_experiments": len(completed),
        "average_accuracy": calculate_average(
            [experiment.get("accuracy") for experiment in completed]
        ),
        "average_precision": calculate_average(
            [experiment.get("precision") for experiment in completed]
        ),
        "average_recall": calculate_average(
            [experiment.get("recall") for experiment in completed]
        ),
        "average_f1_score": calculate_average(
            [experiment.get("f1_score") for experiment in completed]
        ),
        "average_training_time": calculate_average(
            [experiment.get("training_time") for experiment in completed]
        ),
    }
