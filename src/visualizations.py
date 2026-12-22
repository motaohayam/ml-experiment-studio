
import plotly.express as px

from src import theme


# shared chart styling

def _apply_white_layout(fig, theme="Light", **options):
    """Apply the selected Plotly theme and custom layout options."""
    template = "plotly_dark" if theme == "Dark" else "plotly_white"

    fig.update_layout(
        template=template,
        **options,
    )
    return fig


# --------------------------------------------------
# HOME DASHBOARD
# --------------------------------------------------

def create_accuracy_chart(experiments, theme="Light"):
    """Create a horizontal chart comparing experiment accuracy."""
    fig = px.bar(
        experiments.sort_values("Accuracy"),
        x="Accuracy",
        y="Experiment",
        orientation="h",
        color="Accuracy",
        color_continuous_scale=["#C7D2FE", "#6366F1"],
        labels={
            "Accuracy": "Accuracy (%)",
            "Experiment": "",
        },
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        height=340,
        coloraxis_showscale=False,
        margin=dict(l=5, r=10, t=10, b=5),
        xaxis_range=[0, 100],
    )

def create_training_history_chart(training_history, theme="Light"):
    """Create a chart showing training and validation loss over epochs."""
    fig = px.line(
        training_history,
        x="Epoch",
        y=["Training Loss", "Validation Loss"],
        markers=True,
        color_discrete_sequence=["#6366F1", "#F59E0B"],
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        height=340,
        margin=dict(l=5, r=10, t=10, b=5),
        legend_title_text="",
    )


# --------------------------------------------------
# MODEL COMPARISON
# --------------------------------------------------

def create_performance_comparison_chart(comparison_df):
    """Compare performance metrics across selected experiments."""
    performance_metrics = [
        "Accuracy",
        "Precision",
        "Recall",
        "F1-Score",
    ]

    performance_df = comparison_df[
        ["Experiment"] + performance_metrics
    ].melt(
        id_vars="Experiment",
        var_name="Metric",
        value_name="Score",
    )

    performance_df = performance_df.dropna(
        subset=["Score"]
    )

    fig = px.bar(
        performance_df,
        x="Metric",
        y="Score",
        color="Experiment",
        barmode="group",
        text_auto=".2f",
        title="Model Performance by Evaluation Metric",
        labels={
            "Score": "Score (%)",
            "Metric": "Evaluation Metric",
            "Experiment": "Experiment",
        },
        color_discrete_sequence=px.colors.qualitative.Set2,
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False,
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        height=430,
        legend_title_text="Experiments",
        hovermode="x unified",
        margin=dict(l=20, r=20, t=65, b=20),
    )


def create_loss_comparison_chart(comparison_df):
    """Compare loss values across selected experiments."""
    loss_df = comparison_df[
        ["Experiment", "Loss"]
    ].dropna()

    fig = px.bar(
        loss_df,
        x="Experiment",
        y="Loss",
        color="Experiment",
        text_auto=".4f",
        title="Loss Comparison",
        color_discrete_sequence=px.colors.qualitative.Pastel,
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        height=350,
        showlegend=False,
        xaxis_title="Experiment",
        yaxis_title="Loss",
        margin=dict(l=15, r=15, t=55, b=15),
    )


def create_training_time_comparison_chart(comparison_df):
    """Compare training times across selected experiments."""
    time_df = comparison_df[
        ["Experiment", "Training Time (min)"]
    ].dropna()

    fig = px.bar(
        time_df,
        x="Experiment",
        y="Training Time (min)",
        color="Experiment",
        text_auto=".2f",
        title="Training Time Comparison",
        color_discrete_sequence=px.colors.qualitative.Safe,
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        height=350,
        showlegend=False,
        xaxis_title="Experiment",
        yaxis_title="Training Time (minutes)",
        margin=dict(l=15, r=15, t=55, b=15),
    )


# --------------------------------------------------
# ANALYTICS DASHBOARD
# --------------------------------------------------

def create_activity_chart(daily_activity):
    """Show the number of experiments created over time."""
    fig = px.line(
        daily_activity,
        x="Date",
        y="Experiments",
        markers=True,
        title="Experiments Created Over Time",
        labels={
            "Date": "Date",
            "Experiments": "Number of Experiments",
        },
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20),
    )


def create_model_distribution_chart(model_counts):
    """Show the distribution of experiments by model type."""
    fig = px.pie(
        model_counts,
        names="Model Type",
        values="Experiments",
        hole=0.55,
        title="Experiments by Model Type",
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        margin=dict(l=20, r=20, t=60, b=20),
    )


def create_dataset_distribution_chart(dataset_counts):
    """Show the number of experiments for each dataset."""
    fig = px.bar(
        dataset_counts,
        x="Dataset",
        y="Experiments",
        title="Experiments by Dataset",
        labels={
            "Dataset": "Dataset",
            "Experiments": "Number of Experiments",
        },
        text="Experiments",
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        margin=dict(l=20, r=20, t=60, b=20),
    )


def create_performance_over_time_chart(
    metric_data,
    metric_column,
    selected_metric,
):
    """Show a selected performance metric across experiments."""
    fig = px.scatter(
        metric_data,
        x="created_at",
        y=metric_column,
        color="model_type",
        hover_name="name",
        hover_data=["dataset"],
        title=f"{selected_metric} Across Experiments",
        labels={
            "created_at": "Experiment Date",
            metric_column: selected_metric,
            "model_type": "Model Type",
        },
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        margin=dict(l=20, r=20, t=60, b=20),
    )


def create_training_efficiency_chart(efficiency_df):
    """Explore the relationship between training time and accuracy."""
    fig = px.scatter(
        efficiency_df,
        x="training_time",
        y="accuracy",
        color="model_type",
        size="training_time",
        hover_name="name",
        hover_data=["dataset", "loss"],
        title="Training Time vs. Accuracy",
        labels={
            "training_time": "Training Time (minutes)",
            "accuracy": "Accuracy (%)",
            "model_type": "Model Type",
        },
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        margin=dict(l=20, r=20, t=60, b=20),
    )


def create_recorded_loss_chart(loss_df):
    """Compare recorded loss values across completed experiments."""
    fig = px.bar(
        loss_df,
        x="name",
        y="loss",
        color="model_type",
        title="Recorded Loss by Experiment",
        labels={
            "name": "Experiment",
            "loss": "Loss",
            "model_type": "Model Type",
        },
    )

    return _apply_white_layout(
        fig,
        theme=theme,
        margin=dict(l=20, r=20, t=60, b=20),
    )
