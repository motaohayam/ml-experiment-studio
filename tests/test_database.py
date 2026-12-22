
import sqlite3

import pytest

from src import database


@pytest.fixture
def db(tmp_path, monkeypatch):
    """Provide an isolated temporary database for each test."""

    data_dir = tmp_path / "data"
    database_path = data_dir / "test_experiments.db"

    monkeypatch.setattr(database, "DATA_DIR", data_dir)
    monkeypatch.setattr(database, "DATABASE_PATH", database_path)

    database.initialize_database()

    return database


@pytest.fixture
def sample_experiment():
    return {
        "name": "ResNet-34",
        "model_type": "CNN",
        "dataset": "Oxford 102 Flowers",
        "accuracy": 92.5,
        "precision": 91.8,
        "recall": 92.1,
        "f1_score": 91.9,
        "loss": 0.25,
        "training_time": 120.5,
        "status": "Completed",
        "notes": "Test experiment",
    }


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def test_get_connection_creates_data_directory(tmp_path, monkeypatch):
    data_dir = tmp_path / "new_data"

    monkeypatch.setattr(database, "DATA_DIR", data_dir)
    monkeypatch.setattr(
        database, "DATABASE_PATH", data_dir / "test.db"
    )

    with database.get_connection() as connection:
        assert connection is not None

    assert data_dir.exists()


def test_get_connection_uses_row_factory(db):
    with db.get_connection() as connection:
        assert connection.row_factory is sqlite3.Row


def test_get_connection_commits_changes(db):
    with db.get_connection() as connection:
        connection.execute(
            "CREATE TABLE commit_test (value TEXT)"
        )
        connection.execute(
            "INSERT INTO commit_test VALUES (?)",
            ("saved",),
        )

    with db.get_connection() as connection:
        result = connection.execute(
            "SELECT value FROM commit_test"
        ).fetchone()

    assert result["value"] == "saved"


def test_get_connection_rolls_back_on_error(db):
    with pytest.raises(RuntimeError):
        with db.get_connection() as connection:
            connection.execute(
                "CREATE TABLE rollback_test (value TEXT)"
            )
            raise RuntimeError("Simulated failure")

    with db.get_connection() as connection:
        result = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'rollback_test'
        """).fetchone()

    assert result is None


def test_get_connection_closes_connection_after_use(db):
    with db.get_connection() as connection:
        pass

    with pytest.raises(sqlite3.ProgrammingError):
        connection.execute("SELECT 1")


# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

def test_initialize_database_creates_experiments_table(db):
    with db.get_connection() as connection:
        result = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'experiments'
        """).fetchone()

    assert result is not None


def test_initialize_database_is_idempotent(db):
    db.initialize_database()
    db.initialize_database()

    with db.get_connection() as connection:
        result = connection.execute(
            "SELECT COUNT(*) FROM experiments"
        ).fetchone()

    assert result[0] == 0


# --------------------------------------------------
# ADD EXPERIMENT
# --------------------------------------------------

def test_add_experiment_returns_id(db, sample_experiment):
    experiment_id = db.add_experiment(sample_experiment)

    assert isinstance(experiment_id, int)
    assert experiment_id > 0


def test_add_experiment_stores_all_fields(db, sample_experiment):
    experiment_id = db.add_experiment(sample_experiment)

    result = db.get_experiment(experiment_id)

    assert result is not None

    for field, value in sample_experiment.items():
        assert result[field] == value


@pytest.mark.parametrize(
    "missing_field",
    ["name", "model_type", "dataset"],
)
def test_add_experiment_rejects_missing_required_fields(
    db, sample_experiment, missing_field
):
    experiment = sample_experiment.copy()
    experiment.pop(missing_field)

    with pytest.raises(ValueError, match=missing_field):
        db.add_experiment(experiment)


@pytest.mark.parametrize(
    "missing_field",
    ["name", "model_type", "dataset"],
)
def test_add_experiment_rejects_empty_required_fields(
    db, sample_experiment, missing_field
):
    experiment = sample_experiment.copy()
    experiment[missing_field] = ""

    with pytest.raises(ValueError, match=missing_field):
        db.add_experiment(experiment)


def test_add_experiment_applies_default_values(db):
    experiment = {
        "name": "Simple CNN",
        "model_type": "CNN",
        "dataset": "CIFAR-10",
    }

    experiment_id = db.add_experiment(experiment)
    result = db.get_experiment(experiment_id)

    assert result["status"] == "Completed"
    assert result["notes"] == ""
    assert result["accuracy"] is None
    assert result["loss"] is None


# --------------------------------------------------
# GET EXPERIMENTS
# --------------------------------------------------

def test_get_experiments_returns_all_records(
    db, sample_experiment
):
    db.add_experiment(sample_experiment)

    second = sample_experiment.copy()
    second["name"] = "VGG-16"
    db.add_experiment(second)

    results = db.get_experiments()

    assert len(results) == 2


def test_get_experiments_returns_newest_first(
    db, sample_experiment
):
    first_id = db.add_experiment(sample_experiment)

    second = sample_experiment.copy()
    second["name"] = "VGG-16"
    second_id = db.add_experiment(second)

    results = db.get_experiments()

    assert results[0]["id"] == second_id
    assert results[1]["id"] == first_id


def test_get_experiments_returns_empty_list(db):
    assert db.get_experiments() == []


# --------------------------------------------------
# GET ONE EXPERIMENT
# --------------------------------------------------

def test_get_experiment_returns_correct_record(
    db, sample_experiment
):
    experiment_id = db.add_experiment(sample_experiment)

    result = db.get_experiment(experiment_id)

    assert result["id"] == experiment_id
    assert result["name"] == "ResNet-34"


def test_get_experiment_returns_none_for_unknown_id(db):
    assert db.get_experiment(999) is None


# --------------------------------------------------
# UPDATE EXPERIMENT
# --------------------------------------------------

def test_update_experiment_modifies_existing_record(
    db, sample_experiment
):
    experiment_id = db.add_experiment(sample_experiment)

    updated = sample_experiment.copy()
    updated["name"] = "Updated ResNet-34"
    updated["accuracy"] = 95.0

    result = db.update_experiment(experiment_id, updated)

    assert result is True

    stored = db.get_experiment(experiment_id)

    assert stored["name"] == "Updated ResNet-34"
    assert stored["accuracy"] == 95.0


def test_update_experiment_returns_false_for_unknown_id(
    db, sample_experiment
):
    result = db.update_experiment(999, sample_experiment)

    assert result is False


@pytest.mark.parametrize(
    "missing_field",
    ["name", "model_type", "dataset"],
)
def test_update_experiment_rejects_missing_required_fields(
    db, sample_experiment, missing_field
):
    experiment_id = db.add_experiment(sample_experiment)

    updated = sample_experiment.copy()
    updated.pop(missing_field)

    with pytest.raises(ValueError, match=missing_field):
        db.update_experiment(experiment_id, updated)


# --------------------------------------------------
# DELETE EXPERIMENT
# --------------------------------------------------

def test_delete_experiment_removes_record(
    db, sample_experiment
):
    experiment_id = db.add_experiment(sample_experiment)

    result = db.delete_experiment(experiment_id)

    assert result is True
    assert db.get_experiment(experiment_id) is None


def test_delete_experiment_returns_false_for_unknown_id(db):
    assert db.delete_experiment(999) is False


# --------------------------------------------------
# EXPERIMENT COUNT
# --------------------------------------------------

def test_get_experiment_count_returns_zero_for_empty_database(db):
    assert db.get_experiment_count() == 0


def test_get_experiment_count_returns_correct_total(
    db, sample_experiment
):
    db.add_experiment(sample_experiment)

    second = sample_experiment.copy()
    second["name"] = "VGG-16"
    db.add_experiment(second)

    assert db.get_experiment_count() == 2


def test_get_experiment_count_updates_after_deletion(
    db, sample_experiment
):
    experiment_id = db.add_experiment(sample_experiment)

    assert db.get_experiment_count() == 1

    db.delete_experiment(experiment_id)

    assert db.get_experiment_count() == 0
