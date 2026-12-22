
import streamlit as st


THEMES = {
    "Light": {
        "background": "#F7F8FC",
        "surface": "#FFFFFF",
        "text": "#17233F",
        "muted": "#7C8498",
        "border": "#E9ECF3",
        "card_label": "#858DA1",
        "success": "#16A37B",
        "chart_template": "plotly_white",
    },
    "Dark": {
        "background": "#111827",
        "surface": "#1F2937",
        "text": "#F3F4F6",
        "muted": "#AAB4C5",
        "border": "#374151",
        "card_label": "#AAB4C5",
        "success": "#34D399",
        "chart_template": "plotly_dark",
    },
}


def save_theme_preference():
    """Save the selected theme independently of the widget."""
    st.session_state.app_theme = st.session_state.app_theme_widget


def apply_theme():
    """Render the shared theme selector and apply application styling."""

    # Persistent application preference
    if "app_theme" not in st.session_state:
        st.session_state.app_theme = "Light"

    # Restore the selector from the saved preference
    if "app_theme_widget" not in st.session_state:
        st.session_state.app_theme_widget = st.session_state.app_theme

    with st.sidebar:
        st.markdown("## 🧪 ML Studio")
        st.caption("MACHINE LEARNING WORKSPACE")

        st.divider()

        st.markdown("### Workspace")
        st.caption("Demo workspace")

        st.divider()

        st.caption("ML Experiment Studio")
        st.caption("Version 0.1.0")

        st.divider()

        st.markdown("### Appearance")

        st.radio(
            "Choose theme",
            options=["Light", "Dark"],
            horizontal=True,
            key="app_theme_widget",
            label_visibility="collapsed",
            on_change=save_theme_preference,
        )

    selected_theme = st.session_state.app_theme
    theme = THEMES[selected_theme]

    st.markdown(
        f"""
        <style>
            .stApp,
            [data-testid="stAppViewContainer"] {{
                background-color: {theme["background"]};
                color: {theme["text"]};
            }}

            [data-testid="stHeader"],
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

            [data-testid="stMarkdownContainer"],
            [data-testid="stWidgetLabel"] {{
                color: {theme["text"]};
            }}

            .stTextInput input,
            .stNumberInput input,
            .stTextArea textarea,
            .stSelectbox div[data-baseweb="select"] {{
                background-color: {theme["surface"]};
                color: {theme["text"]};
            }}

            [data-testid="stDataFrame"] {{
                border: 1px solid {theme["border"]};
                border-radius: 12px;
                overflow: hidden;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    return selected_theme, theme
