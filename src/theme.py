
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

    if "app_theme_widget" not in st.session_state:
        st.session_state.app_theme_widget = st.session_state.app_theme

    selected_theme = st.session_state.app_theme
    theme = THEMES[selected_theme]

    # Compact sidebar branding and appearance controls
    with st.sidebar:

        st.markdown("**Appearance**")

        st.radio(
            "Choose theme",
            options=["Light", "Dark"],
            horizontal=True,
            key="app_theme_widget",
            label_visibility="collapsed",
            on_change=save_theme_preference,
        )

    # Shared application styling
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

            [data-testid="stSidebar"] > div:first-child {{
                padding-top: 1.5rem;
            }}

            /* Navigation */
            [data-testid="stSidebarNav"] {{
                padding-bottom: 0.75rem;
            }}

            [data-testid="stSidebarNav"] a {{
                border-radius: 9px;
                margin: 3px 0;
                transition: background-color 0.2s ease;
            }}

            [data-testid="stSidebarNav"] a:hover {{
                background-color: {theme["background"]};
            }}

            [data-testid="stSidebarNav"] a[aria-current="page"] {{
                background-color: #E9EDFF;
                color: #5965D8;
                font-weight: 650;
            }}

            /* Branding */
            .sidebar-brand {{
                display: flex;
                align-items: center;
                gap: 12px;
                padding: 12px 4px;
            }}

            .sidebar-brand-icon {{
                display: flex;
                align-items: center;
                justify-content: center;
                width: 42px;
                height: 42px;
                border-radius: 12px;
                background: #E9EDFF;
                font-size: 21px;
            }}

            .sidebar-brand-title {{
                color: {theme["text"]};
                font-size: 1.05rem;
                font-weight: 750;
            }}

            .sidebar-brand-caption {{
                color: {theme["muted"]};
                font-size: 0.65rem;
                letter-spacing: 1px;
                margin-top: 3px;
            }}

            .sidebar-separator {{
                height: 1px;
                background: {theme["border"]};
                margin: 12px 0 20px 0;
            }}

            .sidebar-version {{
                color: {theme["muted"]};
                font-size: 0.72rem;
                margin-top: 22px;
                padding-top: 12px;
                border-top: 1px solid {theme["border"]};
            }}

            [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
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
