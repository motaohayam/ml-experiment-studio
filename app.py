
import streamlit as st
import pandas as pd
import plotly.express as px

# the page configuration 

st.set_page_config(
    page_title="ML Experiment Studio",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# styling

st.markdown("""
<style>
    .stApp {
        background-color: #F7F8FC;
    }

    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E9ECF3;
    }

    .main-title {
        font-size: 2.2rem;
        font-weight: 750;
        color: #17233F;
        letter-spacing: -1px;
        margin-bottom: 4px;
    }

    .subtitle {
        color: #7C8498;
        font-size: 0.95rem;
        margin-bottom: 28px;
    }

    .metric-card {
        background: #FFFFFF;
        border: 1px solid #E9ECF3;
        border-radius: 14px;
        padding: 20px;
        min-height: 125px;
    }

    .metric-label {
        color: #858DA1;
        font-size: 0.85rem;
        font-weight: 500;
    }

    .metric-value {
        color: #17233F;
        font-size: 1.8rem;
        font-weight: 750;
        margin-top: 8px;
    }

    .metric-note {
        color: #16A37B;
        font-size: 0.8rem;
        margin-top: 5px;
    }

    .section-title {
        color: #17233F;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 25px;
        margin-bottom: 12px;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #E9ECF3;
        border-radius: 12px;
        overflow: hidden;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)



# SAMPLE EXPERIMENT DATA

# illustrative demo records, not real model training results.

experiments = pd.DataFrame({
    "Experiment": [
        "ResNet-34",
        "EfficientNet-B0",
        "MobileNetV3",
        "Vision Transformer",
        "DenseNet-121"
    ],
    "Model": [
        "CNN",
        "CNN",
        "CNN",
        "Transformer",
        "CNN"
    ],
    "Dataset": [
        "Oxford Flowers 102",
        "Oxford Flowers 102",
        "Oxford Flowers 102",
        "Oxford Flowers 102",
        "Oxford Flowers 102"
    ],
    "Accuracy": [94.2, 92.8, 89.6, 95.1, 93.5],
    "F1 Score": [93.8, 92.4, 89.1, 94.7, 93.1],
    "Training Time": [18.5, 14.2, 9.8, 24.6, 20.1],
    "Status": [
        "Completed",
        "Completed",
        "Completed",
        "Completed",
        "Completed"
    ]
})

# Illustrative training history
training_history = pd.DataFrame({
    "Epoch": list(range(1, 11)),
    "Training Loss": [
        1.85, 1.42, 1.08, 0.82, 0.65,
        0.51, 0.40, 0.32, 0.26, 0.21
    ],
    "Validation Loss": [
        1.92, 1.51, 1.19, 0.94, 0.79,
        0.68, 0.60, 0.55, 0.52, 0.50
    ]
})


# Sidebar

with st.sidebar:

    st.markdown("## 🧪 ML Studio")

    st.caption("MACHINE LEARNING WORKSPACE")

    st.divider()

    st.markdown("### Workspace")
    st.caption("Demo workspace")

    st.divider()

    st.caption("ML Experiment Studio")
    st.caption("Version 0.1.0")


# Header

st.markdown(
    '<div class="main-title">Experiment Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your workspace for tracking, analyzing, and comparing '
    'machine learning experiments.'
    '</div>',
    unsafe_allow_html=True
)


# key performance indicators

total_experiments = len(experiments)
completed = len(experiments[experiments["Status"] == "Completed"])
best_accuracy = experiments["Accuracy"].max()
average_accuracy = experiments["Accuracy"].mean()

col1, col2, col3, col4 = st.columns(4)

metrics = [
    (col1, "TOTAL EXPERIMENTS", str(total_experiments), "Registered runs"),
    (col2, "COMPLETED RUNS", str(completed), "Successfully completed"),
    (col3, "BEST ACCURACY", f"{best_accuracy:.1f}%", "Highest recorded"),
    (col4, "AVERAGE ACCURACY", f"{average_accuracy:.1f}%", "Across demo runs")
]

for column, label, value, note in metrics:
    with column:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """, unsafe_allow_html=True)


st.caption(
    "Demo workspace · All displayed experiment values are illustrative."
)


# Charts

st.markdown(
    '<div class="section-title">Performance Analytics</div>',
    unsafe_allow_html=True
)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.markdown("##### Model Accuracy")

    accuracy_chart = px.bar(
        experiments.sort_values("Accuracy"),
        x="Accuracy",
        y="Experiment",
        orientation="h",
        color="Accuracy",
        color_continuous_scale=["#C7D2FE", "#6366F1"],
        labels={"Accuracy": "Accuracy (%)", "Experiment": ""}
    )

    accuracy_chart.update_layout(
        template="plotly_white",
        height=340,
        coloraxis_showscale=False,
        margin=dict(l=5, r=10, t=10, b=5),
        xaxis_range=[0, 100]
    )

    st.plotly_chart(accuracy_chart, use_container_width=True)


with chart_col2:

    st.markdown("##### Training vs Validation Loss")

    loss_chart = px.line(
        training_history,
        x="Epoch",
        y=["Training Loss", "Validation Loss"],
        markers=True,
        color_discrete_sequence=["#6366F1", "#F59E0B"]
    )

    loss_chart.update_layout(
        template="plotly_white",
        height=340,
        margin=dict(l=5, r=10, t=10, b=5),
        legend_title_text=""
    )

    st.plotly_chart(loss_chart, use_container_width=True)


# recent experiments

st.markdown(
    '<div class="section-title">Recent Experiments</div>',
    unsafe_allow_html=True
)

st.dataframe(
    experiments,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Accuracy": st.column_config.NumberColumn(
            "Accuracy",
            format="%.1f%%"
        ),
        "F1 Score": st.column_config.NumberColumn(
            "F1 Score",
            format="%.1f%%"
        ),
        "Training Time": st.column_config.NumberColumn(
            "Training Time",
            format="%.1f min"
        )
    }
)

st.markdown("---")

st.caption(
    "ML Experiment Studio · Built with Python, Streamlit, Pandas and Plotly."
)
