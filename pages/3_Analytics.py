
import streamlit as st
import pandas as pd
import plotly.express as px

from src.database import initialize_database, get_experiments
from src.theme import apply_theme

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

selected_theme, theme = apply_theme()

# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown(
    f"""
    <style>
        .block-container {{
            padding-top: 2rem;
            padding-bottom: 3rem;
        }}

        .page-description {{
            color: {theme["muted"]};
            font-size: 0.95rem;
            margin-top: -10px;
            margin-bottom: 25px;
        }}

        .section-description {{
            color: {theme["muted"]};
            font-size: 0.88rem;
            margin-top: -10px;
            margin-bottom: 18px;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# LOAD DATABASE
# --------------------------------------------------

initialize_database()

experiments = get_experiments()

st.title("Analytics Dashboard")

st.markdown(
    """
    <p class="page-description">
        Explore experiment activity, dataset usage, model distribution,
        and machine learning performance across your recorded runs.
    </p>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# CHECK DATABASE
# --------------------------------------------------

if not experiments:
    st.info(
        "No experiments are available yet. "
        "Add experiments to start exploring your analytics."
    )
    st.stop()


# --------------------------------------------------
# DATA PREPARATION
# --------------------------------------------------

df = pd.DataFrame(experiments)

df["created_at"] = pd.to_datetime(
    df["created_at"],
    errors="coerce"
)

for column in [
    "accuracy",
    "precision",
    "recall",
    "f1_score",
    "loss",
    "training_time",
]:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


# --------------------------------------------------
# FILTERS
# --------------------------------------------------

st.subheader("Explore Your Experiments")

filter_col1, filter_col2, filter_col3 = st.columns(3)

with filter_col1:
    selected_statuses = st.multiselect(
        "Experiment Status",
        options=sorted(df["status"].dropna().unique()),
        default=sorted(df["status"].dropna().unique()),
    )

with filter_col2:
    selected_models = st.multiselect(
        "Model Type",
        options=sorted(df["model_type"].dropna().unique()),
        default=sorted(df["model_type"].dropna().unique()),
    )

with filter_col3:
    selected_datasets = st.multiselect(
        "Dataset",
        options=sorted(df["dataset"].dropna().unique()),
        default=sorted(df["dataset"].dropna().unique()),
    )


filtered_df = df[
    df["status"].isin(selected_statuses)
    & df["model_type"].isin(selected_models)
    & df["dataset"].isin(selected_datasets)
].copy()


if filtered_df.empty:
    st.warning(
        "No experiments match your selected filters. "
        "Try changing your selections."
    )
    st.stop()


# --------------------------------------------------
# OVERVIEW METRICS
# --------------------------------------------------

st.divider()
st.subheader("Experiment Overview")

completed_df = filtered_df[
    filtered_df["status"] == "Completed"
]

total_experiments = len(filtered_df)
completed_count = len(completed_df)

average_accuracy = completed_df["accuracy"].mean()
average_training_time = completed_df["training_time"].mean()

overview_col1, overview_col2, overview_col3, overview_col4 = (
    st.columns(4)
)

overview_col1.metric(
    "Total Experiments",
    f"{total_experiments:,}",
)

overview_col2.metric(
    "Completed Runs",
    f"{completed_count:,}",
)

overview_col3.metric(
    "Average Accuracy",
    (
        f"{average_accuracy:.2f}%"
        if pd.notna(average_accuracy)
        else "N/A"
    ),
)

overview_col4.metric(
    "Avg. Training Time",
    (
        f"{average_training_time:.2f} min"
        if pd.notna(average_training_time)
        else "N/A"
    ),
)

st.caption(
    "Performance averages are calculated using completed experiments "
    "with available metric values."
)


# --------------------------------------------------
# EXPERIMENT ACTIVITY
# --------------------------------------------------

st.divider()
st.subheader("Experiment Activity")

st.markdown(
    """
    <p class="section-description">
        Track how your experiment activity changes over time.
    </p>
    """,
    unsafe_allow_html=True,
)

activity_df = filtered_df.dropna(
    subset=["created_at"]
).copy()

if not activity_df.empty:

    activity_df["Date"] = (
        activity_df["created_at"].dt.date
    )

    daily_activity = (
        activity_df
        .groupby("Date")
        .size()
        .reset_index(name="Experiments")
    )

    fig_activity = px.line(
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

    fig_activity.update_layout(
        template=theme["chart_template"],
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(
        fig_activity,
        use_container_width=True,
        theme=None,
    )

else:
    st.info("No valid experiment dates are available.")


# --------------------------------------------------
# MODEL AND DATASET DISTRIBUTION
# --------------------------------------------------

st.divider()
st.subheader("Model and Dataset Distribution")

distribution_col1, distribution_col2 = st.columns(2)

with distribution_col1:

    model_counts = (
        filtered_df["model_type"]
        .value_counts()
        .reset_index()
    )

    model_counts.columns = [
        "Model Type",
        "Experiments",
    ]

    fig_models = px.pie(
        model_counts,
        names="Model Type",
        values="Experiments",
        hole=0.55,
        title="Experiments by Model Type",
    )

    fig_models.update_layout(
        template=theme["chart_template"],
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(
        fig_models,
        use_container_width=True,
        theme=None,
    )


with distribution_col2:

    dataset_counts = (
        filtered_df["dataset"]
        .value_counts()
        .reset_index()
    )

    dataset_counts.columns = [
        "Dataset",
        "Experiments",
    ]

    fig_datasets = px.bar(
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

    fig_datasets.update_layout(
        template=theme["chart_template"],
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(
        fig_datasets,
        use_container_width=True,
        theme=None,
    )


# --------------------------------------------------
# PERFORMANCE ANALYSIS
# --------------------------------------------------

st.divider()
st.subheader("Performance Analysis")

st.markdown(
    """
    <p class="section-description">
        Examine evaluation metrics across your completed experiments.
        Higher values are generally better for these performance metrics.
    </p>
    """,
    unsafe_allow_html=True,
)

performance_df = completed_df.copy()

metric_options = {
    "Accuracy": "accuracy",
    "Precision": "precision",
    "Recall": "recall",
    "F1-Score": "f1_score",
}

available_metrics = [
    label
    for label, column in metric_options.items()
    if performance_df[column].notna().any()
]

if available_metrics:

    selected_metric = st.selectbox(
        "Select Performance Metric",
        options=available_metrics,
    )

    metric_column = metric_options[selected_metric]

    metric_data = performance_df.dropna(
        subset=[metric_column]
    ).copy()

    if not metric_data.empty:

        metric_data = metric_data.sort_values(
            "created_at"
        )

        fig_performance = px.scatter(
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

        fig_performance.update_layout(
            template=theme["chart_template"],
            margin=dict(l=20, r=20, t=60, b=20),
        )

        st.plotly_chart(
            fig_performance,
            use_container_width=True,
            theme=None,
        )

else:
    st.info(
        "No completed experiments have available "
        "performance metrics."
    )


# --------------------------------------------------
# TRAINING TIME AND LOSS ANALYSIS
# --------------------------------------------------

st.divider()
st.subheader("Training Efficiency")

st.markdown(
    """
    <p class="section-description">
        Explore the relationship between training time, model accuracy,
        and recorded loss values.
    </p>
    """,
    unsafe_allow_html=True,
)

efficiency_df = completed_df.dropna(
    subset=["training_time", "accuracy"]
).copy()

if not efficiency_df.empty:

    fig_efficiency = px.scatter(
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

    fig_efficiency.update_layout(
        template=theme["chart_template"],
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(
        fig_efficiency,
        use_container_width=True,
        theme=None,
    )

else:
    st.info(
        "At least one completed experiment with both "
        "training time and accuracy is required."
    )


loss_df = completed_df.dropna(
    subset=["loss"]
).copy()

if not loss_df.empty:

    fig_loss = px.bar(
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

    fig_loss.update_layout(
        template=theme["chart_template"],
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(
        fig_loss,
        use_container_width=True,
        theme=None,
    )

else:
    st.info("No completed experiments have recorded loss values.")


# --------------------------------------------------
# EXPERIMENT SUMMARY TABLE
# --------------------------------------------------

st.divider()
st.subheader("Experiment Summary")

summary_columns = [
    "name",
    "model_type",
    "dataset",
    "accuracy",
    "precision",
    "recall",
    "f1_score",
    "loss",
    "training_time",
    "status",
    "created_at",
]

summary_df = filtered_df[summary_columns].copy()

summary_df = summary_df.rename(
    columns={
        "name": "Experiment",
        "model_type": "Model Type",
        "dataset": "Dataset",
        "accuracy": "Accuracy (%)",
        "precision": "Precision (%)",
        "recall": "Recall (%)",
        "f1_score": "F1-Score (%)",
        "loss": "Loss",
        "training_time": "Training Time (min)",
        "status": "Status",
        "created_at": "Created At",
    }
)

st.dataframe(
    summary_df,
    use_container_width=True,
    hide_index=True,
)

st.caption(
    f"Showing {len(summary_df)} experiment(s) matching your filters."
)
