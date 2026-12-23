import runpy
from pathlib import Path

import pytest

MAIN = str(Path(__file__).parents[1] / "main.py")
FAKE_VALUE = "valor-falso-que-nao-pode-aparecer"


@pytest.fixture(autouse=True)
def forbid_input(monkeypatch):
    def fail(*args):
        pytest.fail("input() não deveria ser chamado.")

    monkeypatch.setattr("builtins.input", fail)


@pytest.mark.parametrize(
    ("present", "missing"),
    [
        (["OPENAI_API_KEY"], ["TAVILY_API_KEY"]),
        (["TAVILY_API_KEY"], ["OPENAI_API_KEY"]),
        ([], ["OPENAI_API_KEY", "TAVILY_API_KEY"]),
    ],
)
def test_exits_before_input_when_key_is_missing(monkeypatch, capsys, caplog, present, missing):
    for name in present:
        monkeypatch.setenv(name, FAKE_VALUE)

    with pytest.raises(SystemExit) as error:
        runpy.run_path(MAIN, run_name="__main__")

    # Com texto em sys.exit(), o Python escreve no stderr e sai com código 1.
    message = error.value.code
    assert isinstance(message, str)
    assert all(name in message for name in missing)
    assert all(name not in message for name in present)
    captured = capsys.readouterr()
    assert FAKE_VALUE not in message + captured.out + captured.err + caplog.text


def test_blank_key_counts_as_missing(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", FAKE_VALUE)
    monkeypatch.setenv("TAVILY_API_KEY", "  ")

    with pytest.raises(SystemExit, match="TAVILY_API_KEY"):
        runpy.run_path(MAIN, run_name="__main__")


def test_import_does_not_run_the_program():
    assert callable(runpy.run_path(MAIN, run_name="main")["main"])
