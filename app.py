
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

navigation = st.navigation(
    [home, experiments, model_comparison, analytics],
    position="hidden",
)

# --------------------------------------------------
# CUSTOM SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-icon">🧪</div>
            <div>
                <div class="sidebar-brand-title">
                    ML Experiment Studio
                </div>
                <div class="sidebar-brand-caption">
                    MACHINE LEARNING WORKSPACE
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    st.caption("NAVIGATION")

    st.page_link(home, label="Home", icon="🏠")
    st.page_link(experiments, label="Experiments", icon="📁")
    st.page_link(
        model_comparison,
        label="Model Comparison",
        icon="⚖️",
    )
    st.page_link(analytics, label="Analytics", icon="📈")

# --------------------------------------------------
# RUN SELECTED PAGE
# --------------------------------------------------

navigation.run()
