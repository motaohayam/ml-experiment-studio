from unittest.mock import MagicMock

import pytest

from src import theme


class MockSessionState(dict):
    """A small dictionary that supports Streamlit-style attribute access."""

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name) from None

    def __setattr__(self, name, value):
        self[name] = value


@pytest.fixture
def mock_streamlit(monkeypatch):
    """Mock Streamlit UI methods so theme logic can be tested independently."""

    state = MockSessionState()

    sidebar = MagicMock()
    sidebar.__enter__.return_value = sidebar

    monkeypatch.setattr(theme.st, "session_state", state)
    monkeypatch.setattr(theme.st, "sidebar", sidebar)
    monkeypatch.setattr(theme.st, "markdown", MagicMock())
    monkeypatch.setattr(theme.st, "caption", MagicMock())
    monkeypatch.setattr(theme.st, "divider", MagicMock())
    monkeypatch.setattr(theme.st, "radio", MagicMock())

    return state


def test_themes_contains_light_and_dark():
    assert set(theme.THEMES.keys()) == {"Light", "Dark"}


def test_light_theme_configuration():
    light = theme.THEMES["Light"]

    assert light["background"] == "#F7F8FC"
    assert light["surface"] == "#FFFFFF"
    assert light["text"] == "#17233F"
    assert light["chart_template"] == "plotly_white"


def test_dark_theme_configuration():
    dark = theme.THEMES["Dark"]

    assert dark["background"] == "#111827"
    assert dark["surface"] == "#1F2937"
    assert dark["text"] == "#F3F4F6"
    assert dark["chart_template"] == "plotly_dark"


def test_save_theme_preference(mock_streamlit):
    mock_streamlit["app_theme_widget"] = "Dark"

    theme.save_theme_preference()

    assert mock_streamlit["app_theme"] == "Dark"


def test_apply_theme_defaults_to_light(mock_streamlit):
    selected_theme, configuration = theme.apply_theme()

    assert selected_theme == "Light"
    assert configuration == theme.THEMES["Light"]
    assert mock_streamlit["app_theme"] == "Light"
    assert mock_streamlit["app_theme_widget"] == "Light"


def test_apply_theme_restores_saved_dark_preference(mock_streamlit):
    mock_streamlit["app_theme"] = "Dark"

    selected_theme, configuration = theme.apply_theme()

    assert selected_theme == "Dark"
    assert configuration == theme.THEMES["Dark"]
    assert mock_streamlit["app_theme_widget"] == "Dark"


def test_apply_theme_configures_theme_selector(mock_streamlit):
    theme.apply_theme()

    theme.st.radio.assert_called_once_with(
        "Choose theme",
        options=["Light", "Dark"],
        horizontal=True,
        key="app_theme_widget",
        label_visibility="collapsed",
        on_change=theme.save_theme_preference,
    )


def test_apply_theme_injects_css(mock_streamlit):
    theme.apply_theme()

    markdown_calls = theme.st.markdown.call_args_list

    css_call = next(
        call for call in markdown_calls
        if "<style>" in str(call)
    )

    assert "#F7F8FC" in str(css_call)
    assert "#17233F" in str(css_call)
    assert "unsafe_allow_html=True" in str(css_call)