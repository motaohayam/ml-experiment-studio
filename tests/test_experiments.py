
import pytest

from src import experiments


# --------------------------------------------------
# TEST DATA
# --------------------------------------------------

@pytest.fixture
def sample_experiments():
    return [
        {
            "id": 1,
            "name": "ResNet34",
            "model_type": "CNN",
            "dataset": "Oxford Flowers 102",
            "accuracy": 94.0,
            "precision": 93.0,
            "recall": 92.0,
            "f1_score": 92.5,
            "training_time": 18.0,
            "status": "Completed",
        },
        {
            "id": 2,
            "name": "EfficientNet",
            "model_type": "CNN",
            "dataset": "Oxford Flowers 102",
            "accuracy": 91.0,
            "precision": 90.0,
            "recall": 89.0,
            "f1_score": 89.5,
            "training_time": 12.0,
            "status": "Completed",
        },
        {
            "id": 3,
            "name": "ViT",
            "model_type": "Transformer",
            "dataset": "CIFAR-10",
            "accuracy": 96.0,
            "precision": 95.0,
            "recall": 94.0,
            "f1_score": 94.5,
            "training_time": 25.0,
            "status": "Running",
        },
    ]


# --------------------------------------------------
# CRUD OPERATIONS
# --------------------------------------------------

def test_create_experiment(monkeypatch):
    experiment = {
        "name": "ResNet34",
        "model_type": "CNN",
        "dataset": "Oxford Flowers 102",
        "accuracy": 94.0,
    }

    def fake_add_experiment(data):
        assert data == experiment
        return 10

    monkeypatch.setattr(
        experiments.database,
        "add_experiment",
        fake_add_experiment,
    )

    assert experiments.create_experiment(experiment) == 10


def test_create_experiment_rejects_invalid_metrics(monkeypatch):
    experiment = {
        "name": "Invalid Model",
        "model_type": "CNN",
        "dataset": "Test Dataset",
        "accuracy": 105,
    }

    def fake_add_experiment(data):
        pytest.fail("Database should not be called.")

    monkeypatch.setattr(
        experiments.database,
        "add_experiment",
        fake_add_experiment,
    )

    with pytest.raises(ValueError):
        experiments.create_experiment(experiment)


def test_list_experiments(monkeypatch):
    expected = [{"id": 1, "name": "ResNet34"}]

    monkeypatch.setattr(
        experiments.database,
        "get_experiments",
        lambda: expected,
    )

    assert experiments.list_experiments() == expected


def test_get_experiment_by_id(monkeypatch):
    expected = {"id": 5, "name": "ViT"}

    monkeypatch.setattr(
        experiments.database,
        "get_experiment",
        lambda experiment_id: expected,
    )

    assert experiments.get_experiment_by_id(5) == expected


def test_edit_experiment(monkeypatch):
    experiment = {
        "name": "Updated Model",
        "model_type": "CNN",
        "dataset": "Test Dataset",
        "accuracy": 95.0,
    }

    monkeypatch.setattr(
        experiments.database,
        "update_experiment",
        lambda experiment_id, data: (
            experiment_id == 5 and data == experiment
        ),
    )

    assert experiments.edit_experiment(5, experiment) is True


def test_remove_experiment(monkeypatch):
    monkeypatch.setattr(
        experiments.database,
        "delete_experiment",
        lambda experiment_id: experiment_id == 5,
    )

    assert experiments.remove_experiment(5) is True


# --------------------------------------------------
# FILTERING
# --------------------------------------------------

def test_filter_by_status(sample_experiments):
    result = experiments.filter_experiments(
        sample_experiments,
        statuses=["Completed"],
    )

    assert len(result) == 2


def test_filter_by_model_type(sample_experiments):
    result = experiments.filter_experiments(
        sample_experiments,
        model_types=["Transformer"],
    )

    assert len(result) == 1
    assert result[0]["name"] == "ViT"


def test_filter_by_dataset(sample_experiments):
    result = experiments.filter_experiments(
        sample_experiments,
        datasets=["CIFAR-10"],
    )

    assert len(result) == 1
    assert result[0]["name"] == "ViT"


def test_filter_by_multiple_conditions(sample_experiments):
    result = experiments.filter_experiments(
        sample_experiments,
        statuses=["Completed"],
        model_types=["CNN"],
        datasets=["Oxford Flowers 102"],
    )

    assert len(result) == 2


def test_filter_with_empty_selection(sample_experiments):
    result = experiments.filter_experiments(
        sample_experiments,
        statuses=[],
    )

    assert result == []


def test_filter_without_conditions(sample_experiments):
    result = experiments.filter_experiments(sample_experiments)

    assert result == sample_experiments


# --------------------------------------------------
# SUMMARIES
# --------------------------------------------------

def test_summarize_experiments(sample_experiments):
    result = experiments.summarize_experiments(sample_experiments)

    assert result["total_experiments"] == 3
    assert result["completed_experiments"] == 2
    assert result["average_accuracy"] == 92.5
    assert result["average_precision"] == 91.5
    assert result["average_recall"] == 90.5
    assert result["average_f1_score"] == 91.0
    assert result["average_training_time"] == 15.0


def test_summarize_experiments_ignores_missing_metrics():
    data = [
        {
            "status": "Completed",
            "accuracy": 90.0,
            "precision": None,
            "recall": 80.0,
            "f1_score": None,
            "training_time": 10.0,
        },
        {
            "status": "Completed",
            "accuracy": None,
            "precision": 85.0,
            "recall": None,
            "f1_score": 88.0,
            "training_time": None,
        },
    ]

    result = experiments.summarize_experiments(data)

    assert result["average_accuracy"] == 90.0
    assert result["average_precision"] == 85.0
    assert result["average_recall"] == 80.0
    assert result["average_f1_score"] == 88.0
    assert result["average_training_time"] == 10.0


def test_summarize_experiments_without_completed_runs():
    data = [
        {
            "status": "Running",
            "accuracy": 95.0,
            "training_time": 20.0,
        }
    ]

    result = experiments.summarize_experiments(data)

    assert result["total_experiments"] == 1
    assert result["completed_experiments"] == 0
    assert result["average_accuracy"] is None
    assert result["average_training_time"] is None


def test_summarize_empty_experiment_list():
    result = experiments.summarize_experiments([])

    assert result["total_experiments"] == 0
    assert result["completed_experiments"] == 0
    assert result["average_accuracy"] is None
