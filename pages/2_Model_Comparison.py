
import streamlit as st
import pandas as pd
import plotly.express as px

from src.database import initialize_database, get_experiments


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Model Comparison | ML Experiment Studio",
    page_icon="📊",
    layout="wide",
)

# --------------------------------------------------
# Styling
# --------------------------------------------------

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        .page-description {
            color: #64748b;
            font-size: 0.95rem;
            margin-top: -10px;
            margin-bottom: 25px;
        }

        .comparison-card {
            background-color: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 12px;
        }

        .comparison-label {
            color: #64748b;
            font-size: 0.85rem;
        }

        .comparison-value {
            color: #1e293b;
            font-size: 1.25rem;
            font-weight: 700;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Database
# --------------------------------------------------

initialize_database()
experiments = get_experiments()

st.title("Model Comparison")
st.markdown(
    """
    <p class="page-description">
        Compare machine learning experiments, evaluate model performance,
        and identify the most effective configurations.
    </p>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Filter completed experiments
# --------------------------------------------------

completed_experiments = [
    experiment
    for experiment in experiments
    if experiment.get("status") == "Completed"
]

if not completed_experiments:
    st.info(
        "No completed experiments are available yet. "
        "Add experiments and mark them as Completed to start comparing models."
    )
    st.stop()


# --------------------------------------------------
# Experiment selection
# --------------------------------------------------

st.subheader("Select Experiments")

st.caption(
    "Choose at least two completed experiments to compare their performance."
)

experiment_lookup = {
    experiment["id"]: experiment
    for experiment in completed_experiments
}

experiment_ids = list(experiment_lookup.keys())

default_selection = experiment_ids[:min(3, len(experiment_ids))]

selected_ids = st.multiselect(
    "Experiments to compare",
    options=experiment_ids,
    default=default_selection,
    format_func=lambda experiment_id: (
        f'{experiment_lookup[experiment_id]["name"]} '
        f'— {experiment_lookup[experiment_id]["model_type"]}'
    ),
    help="Select two or more completed experiments.",
)

if len(selected_ids) < 2:
    st.warning("Please select at least two experiments to compare.")
    st.stop()


selected_experiments = [
    experiment_lookup[experiment_id]
    for experiment_id in selected_ids
]


# --------------------------------------------------
# Prepare comparison data
# --------------------------------------------------

comparison_data = []

for experiment in selected_experiments:
    comparison_data.append(
        {
            "Experiment": experiment["name"],
            "Model Type": experiment["model_type"],
            "Dataset": experiment["dataset"],
            "Accuracy": experiment.get("accuracy"),
            "Precision": experiment.get("precision"),
            "Recall": experiment.get("recall"),
            "F1-Score": experiment.get("f1_score"),
            "Loss": experiment.get("loss"),
            "Training Time (min)": experiment.get("training_time"),
        }
    )

comparison_df = pd.DataFrame(comparison_data)


# --------------------------------------------------
# Performance comparison
# --------------------------------------------------

st.divider()
st.subheader("Performance Overview")

st.caption(
    "Compare the main evaluation metrics across your selected experiments. "
    "Higher values are better for Accuracy, Precision, Recall, and F1-Score."
)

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

performance_df = performance_df.dropna(subset=["Score"])

if not performance_df.empty:

    fig_performance = px.bar(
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

    fig_performance.update_layout(
        template="plotly_white",
        height=430,
        legend_title_text="Experiments",
        hovermode="x unified",
        margin=dict(l=20, r=20, t=65, b=20),
    )

    fig_performance.update_traces(
        textposition="outside",
        cliponaxis=False,
    )

    st.plotly_chart(
        fig_performance,
        use_container_width=True,
    )

else:
    st.info("No performance metrics are available for the selected experiments.")


# --------------------------------------------------
# Best-performing experiment
# --------------------------------------------------

st.divider()
st.subheader("Metric Leaders")

st.caption(
    "The experiment with the highest recorded value for each performance metric."
)

leader_columns = st.columns(4)

for column, metric in zip(leader_columns, performance_metrics):

    available_values = comparison_df[
        ["Experiment", metric]
    ].dropna()

    with column:

        if available_values.empty:
            st.metric(
                label=f"Best {metric}",
                value="N/A",
            )
        else:
            best_index = available_values[metric].idxmax()
            best_experiment = available_values.loc[best_index]

            st.metric(
                label=f"Best {metric}",
                value=f'{best_experiment[metric]:.2f}%',
            )

            st.caption(best_experiment["Experiment"])


# --------------------------------------------------
# Loss and training time
# --------------------------------------------------

st.divider()
st.subheader("Training Efficiency")

st.caption(
    "Compare model loss and training duration. "
    "Lower values are generally preferable for both metrics."
)

loss_column, time_column = st.columns(2)

with loss_column:

    loss_df = comparison_df[
        ["Experiment", "Loss"]
    ].dropna()

    st.markdown("**Model Loss**")

    if not loss_df.empty:

        fig_loss = px.bar(
            loss_df,
            x="Experiment",
            y="Loss",
            color="Experiment",
            text_auto=".4f",
            title="Loss Comparison",
            color_discrete_sequence=px.colors.qualitative.Pastel,
        )

        fig_loss.update_layout(
            template="plotly_white",
            height=350,
            showlegend=False,
            xaxis_title="Experiment",
            yaxis_title="Loss",
            margin=dict(l=15, r=15, t=55, b=15),
        )

        st.plotly_chart(
            fig_loss,
            use_container_width=True,
        )

    else:
        st.info("Loss values are not available.")

with time_column:

    time_df = comparison_df[
        ["Experiment", "Training Time (min)"]
    ].dropna()

    st.markdown("**Training Time**")

    if not time_df.empty:

        fig_time = px.bar(
            time_df,
            x="Experiment",
            y="Training Time (min)",
            color="Experiment",
            text_auto=".2f",
            title="Training Time Comparison",
            color_discrete_sequence=px.colors.qualitative.Safe,
        )

        fig_time.update_layout(
            template="plotly_white",
            height=350,
            showlegend=False,
            xaxis_title="Experiment",
            yaxis_title="Training Time (minutes)",
            margin=dict(l=15, r=15, t=55, b=15),
        )

        st.plotly_chart(
            fig_time,
            use_container_width=True,
        )

    else:
        st.info("Training time values are not available.")


# --------------------------------------------------
# Detailed comparison table
# --------------------------------------------------

st.divider()
st.subheader("Detailed Comparison")

st.caption(
    "Review the recorded metrics and experiment configurations side by side."
)

display_columns = [
    "Experiment",
    "Model Type",
    "Dataset",
    "Accuracy",
    "Precision",
    "Recall",
    "F1-Score",
    "Loss",
    "Training Time (min)",
]

display_df = comparison_df[display_columns].copy()

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Accuracy": st.column_config.NumberColumn(
            "Accuracy (%)",
            format="%.2f",
        ),
        "Precision": st.column_config.NumberColumn(
            "Precision (%)",
            format="%.2f",
        ),
        "Recall": st.column_config.NumberColumn(
            "Recall (%)",
            format="%.2f",
        ),
        "F1-Score": st.column_config.NumberColumn(
            "F1-Score (%)",
            format="%.2f",
        ),
        "Loss": st.column_config.NumberColumn(
            "Loss",
            format="%.4f",
        ),
        "Training Time (min)": st.column_config.NumberColumn(
            "Training Time (min)",
            format="%.2f",
        ),
    },
)


# --------------------------------------------------
# Experiment details
# --------------------------------------------------

with st.expander("View selected experiment details"):

    for experiment in selected_experiments:

        st.markdown(f"**{experiment['name']}**")

        st.write(
            f"Model: {experiment['model_type']}  \n"
            f"Dataset: {experiment['dataset']}  \n"
            f"Created: {experiment.get('created_at', 'Not available')}"
        )

        notes = experiment.get("notes")

        if notes:
            st.caption(f"Notes: {notes}")

        st.divider()


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.caption(
    "ML Experiment Studio · Model Comparison"
)
