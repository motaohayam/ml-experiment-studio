
import streamlit as st
import pandas as pd

from src import visualizations
from src.database import initialize_database, get_experiments
from src.experiments import summarize_experiments
from src.metrics import get_best_experiment
from src.theme import apply_theme


# --------------------------------------------------
# SHARED APPLICATION THEME
# --------------------------------------------------

selected_theme, theme = apply_theme()


# --------------------------------------------------
# PAGE STYLING
# --------------------------------------------------

st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {theme["background"]};
            color: {theme["text"]};
        }}

        [data-testid="stHeader"] {{
            background-color: transparent;
        }}

        [data-testid="stAppViewContainer"] {{
            background-color: {theme["background"]};
        }}

        [data-testid="stToolbar"] {{
            background-color: transparent;
        }}

        [data-testid="stSidebar"] {{
            background-color: {theme["surface"]};
            border-right: 1px solid {theme["border"]};
        }}

        [data-testid="stSidebar"] * {{
            color: {theme["text"]};
        }}

        .main-title {{
            font-size: 2.2rem;
            font-weight: 750;
            color: {theme["text"]};
            letter-spacing: -1px;
            margin-bottom: 4px;
        }}

        .subtitle {{
            color: {theme["muted"]};
            font-size: 0.95rem;
            margin-bottom: 28px;
        }}

        .metric-card {{
            background: {theme["surface"]};
            border: 1px solid {theme["border"]};
            border-radius: 14px;
            padding: 20px;
            min-height: 125px;
        }}

        .metric-label {{
            color: {theme["card_label"]};
            font-size: 0.85rem;
            font-weight: 500;
        }}

        .metric-value {{
            color: {theme["text"]};
            font-size: 1.8rem;
            font-weight: 750;
            margin-top: 8px;
        }}

        .metric-note {{
            color: {theme["success"]};
            font-size: 0.8rem;
            margin-top: 5px;
        }}

        .section-title {{
            color: {theme["text"]};
            font-size: 1.15rem;
            font-weight: 700;
            margin-top: 25px;
            margin-bottom: 12px;
        }}

        div[data-testid="stDataFrame"] {{
            border: 1px solid {theme["border"]};
            border-radius: 12px;
            overflow: hidden;
        }}

        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# LOAD DATABASE
# --------------------------------------------------

initialize_database()

experiments = get_experiments()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">Experiment Overview</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    'Your workspace for tracking, analyzing, and comparing '
    'machine learning experiments.'
    '</div>',
    unsafe_allow_html=True,
)


# --------------------------------------------------
# CALCULATE LIVE STATISTICS
# --------------------------------------------------

summary = summarize_experiments(experiments)

completed_experiments = [
    experiment
    for experiment in experiments
    if experiment.get("status") == "Completed"
]

best_experiment = get_best_experiment(
    completed_experiments,
    metric="accuracy",
)

best_accuracy = (
    best_experiment["accuracy"]
    if best_experiment is not None
    else None
)

average_accuracy = summary["average_accuracy"]

total_experiments = summary["total_experiments"]
completed_count = summary["completed_experiments"]

best_accuracy_display = (
    f"{best_accuracy:.1f}%"
    if best_accuracy is not None
    else "N/A"
)

average_accuracy_display = (
    f"{average_accuracy:.1f}%"
    if average_accuracy is not None
    else "N/A"
)


# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

metrics = [
    (
        col1,
        "TOTAL EXPERIMENTS",
        f"{total_experiments:,}",
        "All recorded experiments",
    ),
    (
        col2,
        "COMPLETED RUNS",
        f"{completed_count:,}",
        "Successfully completed",
    ),
    (
        col3,
        "BEST ACCURACY",
        best_accuracy_display,
        "Highest among completed runs",
    ),
    (
        col4,
        "AVERAGE ACCURACY",
        average_accuracy_display,
        "Across completed runs",
    ),
]

for column, label, value, note in metrics:
    with column:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


st.caption(
    "All statistics are calculated from your saved experiment records."
)


# --------------------------------------------------
# PERFORMANCE ANALYTICS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Performance Analytics</div>',
    unsafe_allow_html=True,
)

chart_col1, chart_col2 = st.columns(2)


# --------------------------------------------------
# ACCURACY COMPARISON
# --------------------------------------------------

with chart_col1:

    st.markdown("##### Model Accuracy")

    accuracy_records = [
        {
            "Experiment": experiment["name"],
            "Accuracy": experiment["accuracy"],
        }
        for experiment in experiments
        if experiment.get("accuracy") is not None
    ]

    accuracy_df = pd.DataFrame(accuracy_records)

    if not accuracy_df.empty:

        accuracy_chart = visualizations.create_accuracy_chart(
            accuracy_df,
            theme=selected_theme,
        )

        st.plotly_chart(
            accuracy_chart,
            use_container_width=True,
            theme=None,
        )

    else:
        st.info(
            "No accuracy measurements are available yet."
        )


# --------------------------------------------------
# RECORDED LOSS COMPARISON
# --------------------------------------------------

with chart_col2:

    st.markdown("##### Recorded Loss Comparison")

    loss_records = [
        {
            "name": experiment["name"],
            "loss": experiment["loss"],
            "model_type": experiment["model_type"],
        }
        for experiment in completed_experiments
        if experiment.get("loss") is not None
    ]

    loss_df = pd.DataFrame(loss_records)

    if not loss_df.empty:

        loss_chart = visualizations.create_recorded_loss_chart(
            loss_df
        )

        loss_chart.update_layout(
            template=theme["chart_template"],
            height=340,
            margin=dict(l=5, r=10, t=60, b=5),
        )

        st.plotly_chart(
            loss_chart,
            use_container_width=True,
            theme=None,
        )

    else:
        st.info(
            "No recorded loss measurements are available yet."
        )


# --------------------------------------------------
# RECENT EXPERIMENTS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Recent Experiments</div>',
    unsafe_allow_html=True,
)

if experiments:

    recent_df = pd.DataFrame(experiments[:10])

    recent_df = recent_df.rename(
        columns={
            "name": "Experiment",
            "model_type": "Model",
            "dataset": "Dataset",
            "accuracy": "Accuracy",
            "f1_score": "F1 Score",
            "loss": "Loss",
            "training_time": "Training Time",
            "status": "Status",
            "created_at": "Created At",
        }
    )

    display_columns = [
        "Experiment",
        "Model",
        "Dataset",
        "Accuracy",
        "F1 Score",
        "Loss",
        "Training Time",
        "Status",
        "Created At",
    ]

    recent_df = recent_df[display_columns]

    st.dataframe(
        recent_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Accuracy": st.column_config.NumberColumn(
                "Accuracy",
                format="%.1f%%",
            ),
            "F1 Score": st.column_config.NumberColumn(
                "F1 Score",
                format="%.1f%%",
            ),
            "Loss": st.column_config.NumberColumn(
                "Loss",
                format="%.4f",
            ),
            "Training Time": st.column_config.NumberColumn(
                "Training Time",
                format="%.1f min",
            ),
        },
    )

else:

    st.info(
        "No experiments have been recorded yet. "
        "Create your first experiment to populate this dashboard."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "ML Experiment Studio · Built with Python, Streamlit, Pandas and Plotly."
)
