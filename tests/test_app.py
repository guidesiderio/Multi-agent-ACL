from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).parents[1] / "app.py")


@pytest.mark.parametrize(
    ("present", "disabled"),
    [
        ([], True),
        (["OPENAI_API_KEY"], True),
        (["TAVILY_API_KEY"], True),
        (["OPENAI_API_KEY", "TAVILY_API_KEY"], False),
    ],
)
def test_app_opens_and_blocks_button_without_keys(monkeypatch, present, disabled):
    for name in present:
        monkeypatch.setenv(name, "chave-falsa")

    app = AppTest.from_file(APP, default_timeout=30).run()

    assert not app.exception
    assert not app.error
    button = next(item for item in app.button if item.label == "Generate wedding plan")
    assert button.disabled is disabled
