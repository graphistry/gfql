"""Smoke tests for the executable examples."""
from __future__ import annotations

import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def test_pandas_quickstart_example(capsys: pytest.CaptureFixture[str]) -> None:
    runpy.run_path(str(EXAMPLES / "quickstart.py"), run_name="__main__")
    captured = capsys.readouterr()
    assert "target" in captured.out
    assert "degree" in captured.out


def test_polars_quickstart_example(capsys: pytest.CaptureFixture[str]) -> None:
    pytest.importorskip("polars")
    runpy.run_path(str(EXAMPLES / "quickstart_polars.py"), run_name="__main__")
    captured = capsys.readouterr()
    assert "target" in captured.out
    assert "degree" in captured.out
