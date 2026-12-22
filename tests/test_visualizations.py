
import pandas as pd

from src import visualizations


def test_create_accuracy_chart():
    data = pd.DataFrame({
        "Experiment": ["Model A", "Model B"],
        "Accuracy": [92.5, 95.0],
    })

    fig = visualizations.create_accuracy_chart(data)

    assert fig.data[0].type == "bar"
    assert fig.layout.height == 340
    assert list(fig.layout.xaxis.range) == [0, 100]


def test_create_training_history_chart():
    data = pd.DataFrame({
        "Epoch": [1, 2, 3],
        "Training Loss": [0.8, 0.5, 0.3],
        "Validation Loss": [0.9, 0.6, 0.4],
    })

    fig = visualizations.create_training_history_chart(data)

    assert fig.data[0].type == "scatter"
    assert fig.data[0].mode == "lines+markers"
    assert fig.layout.height == 340


def test_create_performance_comparison_chart():
    data = pd.DataFrame({
        "Experiment": ["Model A", "Model B"],
        "Accuracy": [92.5, 95.0],
        "Precision": [91.0, 94.0],
        "Recall": [90.5, 93.5],
        "F1-Score": [90.7, 93.7],
    })

    fig = visualizations.create_performance_comparison_chart(data)

    assert fig.data[0].type == "bar"
    assert fig.layout.height == 430
    assert fig.layout.barmode == "group"


def test_create_loss_comparison_chart():
    data = pd.DataFrame({
        "Experiment": ["Model A", "Model B"],
        "Loss": [0.25, 0.18],
    })

    fig = visualizations.create_loss_comparison_chart(data)

    assert fig.data[0].type == "bar"
    assert fig.layout.height == 350
    assert fig.layout.showlegend is False


def test_create_training_time_comparison_chart():
    data = pd.DataFrame({
        "Experiment": ["Model A", "Model B"],
        "Training Time (min)": [15.5, 20.2],
    })

    fig = visualizations.create_training_time_comparison_chart(data)

    assert fig.data[0].type == "bar"
    assert fig.layout.height == 350
    assert fig.layout.showlegend is False


def test_create_activity_chart():
    data = pd.DataFrame({
        "Date": pd.to_datetime(["2026-12-20", "2026-12-21"]),
        "Experiments": [2, 4],
    })

    fig = visualizations.create_activity_chart(data)

    assert fig.data[0].type == "scatter"
    assert fig.data[0].mode == "lines+markers"


def test_create_model_distribution_chart():
    data = pd.DataFrame({
        "Model Type": ["CNN", "Transformer"],
        "Experiments": [5, 3],
    })

    fig = visualizations.create_model_distribution_chart(data)

    assert fig.data[0].type == "pie"
    assert fig.data[0].hole == 0.55


def test_create_dataset_distribution_chart():
    data = pd.DataFrame({
        "Dataset": ["Oxford Flowers", "CIFAR-10"],
        "Experiments": [4, 6],
    })

    fig = visualizations.create_dataset_distribution_chart(data)

    assert fig.data[0].type == "bar"


def test_create_performance_over_time_chart():
    data = pd.DataFrame({
        "created_at": pd.to_datetime(["2026-12-20", "2026-12-21"]),
        "accuracy": [92.5, 95.0],
        "model_type": ["CNN", "Transformer"],
        "name": ["Model A", "Model B"],
        "dataset": ["Flowers", "CIFAR-10"],
    })

    fig = visualizations.create_performance_over_time_chart(
        data,
        "accuracy",
        "Accuracy",
    )

    assert fig.data[0].type == "scatter"
    assert fig.layout.title.text == "Accuracy Across Experiments"


def test_create_training_efficiency_chart():
    data = pd.DataFrame({
        "training_time": [15.5, 20.2],
        "accuracy": [92.5, 95.0],
        "model_type": ["CNN", "Transformer"],
        "name": ["Model A", "Model B"],
        "dataset": ["Flowers", "CIFAR-10"],
        "loss": [0.25, 0.18],
    })

    fig = visualizations.create_training_efficiency_chart(data)

    assert fig.data[0].type == "scatter"
    assert fig.data[0].marker.size is not None


def test_create_recorded_loss_chart():
    data = pd.DataFrame({
        "name": ["Model A", "Model B"],
        "loss": [0.25, 0.18],
        "model_type": ["CNN", "Transformer"],
    })

    fig = visualizations.create_recorded_loss_chart(data)

    assert fig.data[0].type == "bar"
    assert fig.layout.title.text == "Recorded Loss by Experiment"
