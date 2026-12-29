"""Static metadata checks for the standalone package baseline."""
from __future__ import annotations

import runpy
from pathlib import Path
from typing import Any

import pytest
import setuptools

from _build_version import (
    VERSION_OVERRIDE_ENV,
    normalize_version,
    package_metadata,
    release_version,
)

ROOT = Path(__file__).resolve().parents[1]


def test_version_normalization_and_dependencies() -> None:
    assert normalize_version(" 0.63.02 ") == "0.63.2"
    assert normalize_version("0.63.2+paired.1") == "0.63.2+paired.1"
    assert normalize_version(" 0.64.0rc1 ") == "0.64.0rc1"
    assert release_version() == "0.63.2"
    metadata = package_metadata()
    assert metadata["version"] == "0.63.2"
    assert metadata["install_requires"] == ["graphistry==0.63.2"]
    assert metadata["extras_require"]["polars"] == ["graphistry[polars]==0.63.2"]


def test_version_override_for_paired_development() -> None:
    metadata = package_metadata(environ={VERSION_OVERRIDE_ENV: "0.64.0+paired.1"})
    assert metadata["version"] == "0.64.0+paired.1"
    assert metadata["install_requires"] == ["graphistry==0.64.0+paired.1"]
    assert metadata["extras_require"]["polars"] == ["graphistry[polars]==0.64.0+paired.1"]
    with pytest.raises(ValueError):
        package_metadata(environ={VERSION_OVERRIDE_ENV: "not a version"})
    with pytest.raises(ValueError):
        package_metadata(environ={VERSION_OVERRIDE_ENV: "  "})


def test_release_input_fails_closed(tmp_path: Path) -> None:
    with pytest.raises(RuntimeError):
        release_version(tmp_path / "missing")
    path = tmp_path / "invalid"
    path.write_text("not a version", encoding="utf-8")
    with pytest.raises(ValueError):
        release_version(path)
    empty = tmp_path / "empty"
    empty.write_text(" \n", encoding="utf-8")
    with pytest.raises(ValueError):
        release_version(empty)


def test_setup_metadata_uses_normalized_version(monkeypatch: pytest.MonkeyPatch) -> None:
    captured: dict[str, Any] = {}

    def fake_setup(**kwargs: Any) -> None:
        captured.update(kwargs)

    monkeypatch.setattr(setuptools, "setup", fake_setup)
    runpy.run_path(str(ROOT / "setup.py"), run_name="__main__")
    assert captured["name"] == "gfql"
    assert captured["version"] == "0.63.2"
    assert captured["install_requires"] == ["graphistry==0.63.2"]
    assert captured["extras_require"]["polars"] == ["graphistry[polars]==0.63.2"]
    assert captured["package_dir"] == {"": "src"}
    assert "gfql" in captured["packages"]
    assert captured["package_data"] == {"gfql": ["py.typed"]}
    assert captured["python_requires"] == ">=3.8"
    assert captured["license_expression"] == "BSD-3-Clause"
    assert captured["license_files"] == ["LICENSE"]
    assert not any(str(c).startswith("License :: ") for c in captured["classifiers"])


def test_setup_metadata_override_from_arbitrary_cwd(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    captured: dict[str, Any] = {}

    def fake_setup(**kwargs: Any) -> None:
        captured.update(kwargs)

    monkeypatch.setenv(VERSION_OVERRIDE_ENV, "0.64.0+paired.2")
    monkeypatch.setattr(setuptools, "setup", fake_setup)
    monkeypatch.chdir(tmp_path)
    runpy.run_path(str(ROOT / "setup.py"), run_name="__main__")
    assert captured["version"] == "0.64.0+paired.2"
    assert captured["install_requires"] == ["graphistry==0.64.0+paired.2"]
    assert captured["extras_require"]["polars"] == ["graphistry[polars]==0.64.0+paired.2"]


def test_typing_marker_and_license_are_present() -> None:
    assert (ROOT / "src" / "gfql" / "py.typed").is_file()
    assert (ROOT / "LICENSE").is_file()
