
import streamlit as st

# --------------------------------------------------
# APPLICATION CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ML Experiment Studio",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# PAGE REGISTRATION
# --------------------------------------------------

home = st.Page(
    "pages/0_Home.py",
    title="Home",
    icon="🏠",
    default=True,
)

experiments = st.Page(
    "pages/1_Experiments.py",
    title="Experiments",
    icon="📁",
)

model_comparison = st.Page(
    "pages/2_Model_Comparison.py",
    title="Model Comparison",
    icon="⚖️",
)

analytics = st.Page(
    "pages/3_Analytics.py",
    title="Analytics",
    icon="📈",
)

# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

navigation = st.navigation(
    {
        "Workspace": [
            home,
            experiments,
            model_comparison,
            analytics,
        ]
    }
)

navigation.run()
