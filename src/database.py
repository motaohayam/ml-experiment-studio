
import sqlite3
from pathlib import Path
from typing import Any
from contextlib import contextmanager
from collections.abc import Iterator

# database config

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATA_DIR / "experiments.db"


# database connection


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    """Open a database connection and close it after use."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        DATABASE_PATH,
        autocommit=False
    )
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


# database initialization

def initialize_database() -> None:
    """Create the experiments table if it does not exist."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS experiments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                model_type TEXT NOT NULL,
                dataset TEXT NOT NULL,
                accuracy REAL,
                precision REAL,
                recall REAL,
                f1_score REAL,
                loss REAL,
                training_time REAL,
                status TEXT NOT NULL DEFAULT 'Completed',
                notes TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()


# add experiment

def add_experiment(experiment: dict[str, Any]) -> int:
    """Insert a new experiment and return its database ID."""

    required_fields = ["name", "model_type", "dataset"]

    for field in required_fields:
        if not experiment.get(field):
            raise ValueError(f"Missing required field: {field}")

    query = """
        INSERT INTO experiments (
            name,
            model_type,
            dataset,
            accuracy,
            precision,
            recall,
            f1_score,
            loss,
            training_time,
            status,
            notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    values = (
        experiment["name"],
        experiment["model_type"],
        experiment["dataset"],
        experiment.get("accuracy"),
        experiment.get("precision"),
        experiment.get("recall"),
        experiment.get("f1_score"),
        experiment.get("loss"),
        experiment.get("training_time"),
        experiment.get("status", "Completed"),
        experiment.get("notes", "")
    )

    with get_connection() as connection:
        cursor = connection.execute(query, values)
        connection.commit()

        return int(cursor.lastrowid)


# get experiments

def get_experiments() -> list[dict[str, Any]]:
    """Retrieve all experiments, newest first."""

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM experiments
            ORDER BY created_at DESC, id DESC
        """).fetchall()

        return [dict(row) for row in rows]


# --------------------------------------------------
# GET ONE EXPERIMENT
# --------------------------------------------------

def get_experiment(experiment_id: int) -> dict[str, Any] | None:
    """Retrieve an experiment by its ID."""

    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM experiments WHERE id = ?",
            (experiment_id,)
        ).fetchone()

        return dict(row) if row else None


# update experiment

def update_experiment(
    experiment_id: int,
    experiment: dict[str, Any]
) -> bool:
    """Update an existing experiment."""

    required_fields = ["name", "model_type", "dataset"]

    for field in required_fields:
        if not experiment.get(field):
            raise ValueError(f"Missing required field: {field}")

    query = """
        UPDATE experiments
        SET
            name = ?,
            model_type = ?,
            dataset = ?,
            accuracy = ?,
            precision = ?,
            recall = ?,
            f1_score = ?,
            loss = ?,
            training_time = ?,
            status = ?,
            notes = ?
        WHERE id = ?
    """

    values = (
        experiment["name"],
        experiment["model_type"],
        experiment["dataset"],
        experiment.get("accuracy"),
        experiment.get("precision"),
        experiment.get("recall"),
        experiment.get("f1_score"),
        experiment.get("loss"),
        experiment.get("training_time"),
        experiment.get("status", "Completed"),
        experiment.get("notes", ""),
        experiment_id
    )

    with get_connection() as connection:
        cursor = connection.execute(query, values)
        connection.commit()

        return cursor.rowcount > 0


# delete experiment

def delete_experiment(experiment_id: int) -> bool:
    """Delete an experiment by its ID."""

    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM experiments WHERE id = ?",
            (experiment_id,)
        )

        connection.commit()

        return cursor.rowcount > 0


# db statistics

def get_experiment_count() -> int:
    """Return the total number of stored experiments."""

    with get_connection() as connection:
        result = connection.execute(
            "SELECT COUNT(*) FROM experiments"
        ).fetchone()

        return int(result[0])
