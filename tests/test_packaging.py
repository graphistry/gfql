"""Verify version inputs and metadata in the built distributions."""
from __future__ import annotations

import sys
import tarfile
from email.parser import BytesParser
from pathlib import Path
from zipfile import ZipFile

import pytest
from packaging.requirements import Requirement

from _build_version import (
    VERSION_OVERRIDE_ENV,
    normalize_version,
    release_version,
)

ROOT = Path(__file__).resolve().parents[1]


def test_version_normalization_and_dependencies() -> None:
    assert normalize_version(" 0.63.02 ") == "0.63.2"
    assert normalize_version("0.63.2+paired.1") == "0.63.2+paired.1"
    assert normalize_version(" 0.64.0rc1 ") == "0.64.0rc1"
    expected_version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert release_version() == expected_version

    assert release_version(environ={VERSION_OVERRIDE_ENV: "0.64.00+paired.1"}) == "0.64.0+paired.1"
    for invalid in ("not a version", "  "):
        with pytest.raises(ValueError):
            release_version(environ={VERSION_OVERRIDE_ENV: invalid})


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


def _check_wheel(path: str, version: str, *, editable: bool = False) -> None:
    with ZipFile(path) as wheel:
        metadata = BytesParser().parsebytes(wheel.read(f"gfql-{version}.dist-info/METADATA"))
        if not editable:
            assert "gfql/py.typed" in wheel.namelist()
            assert "gfql/__init__.py" in wheel.namelist()
            assert not any(name.startswith("src/") for name in wheel.namelist())
            assert wheel.read(f"gfql-{version}.dist-info/licenses/LICENSE") == (ROOT / "LICENSE").read_bytes()
    assert metadata["Name"] == "gfql"
    assert metadata["Version"] == version
    assert metadata["Requires-Python"] == ">=3.8"
    assert metadata["License-Expression"] == "BSD-3-Clause"
    assert metadata["License-File"] == "LICENSE"
    assert not any(c.startswith("License :: ") for c in metadata.get_all("Classifier", []))
    requirements = [Requirement(item) for item in metadata.get_all("Requires-Dist")]
    expected_extras = ("polars", "graphblas", "igraph", "networkx", "networkit")
    assert sorted(
        (str(r) for r in requirements if r.name == "graphistry"),
    ) == sorted(
        [
            str(Requirement(f"graphistry=={version}")),
            *(str(Requirement(f"graphistry[{extra}]=={version}; extra == '{extra}'")) for extra in expected_extras),
        ]
    )


@pytest.mark.skipif(sys.version_info < (3, 9), reason="setuptools>=77 and build require Python >= 3.9")
def test_build_pair(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    build_mod = pytest.importorskip("build")
    ProjectBuilder = build_mod.ProjectBuilder

    monkeypatch.chdir(tmp_path)
    project = ProjectBuilder(str(ROOT))
    original = (ROOT / "VERSION").read_bytes()
    monkeypatch.delenv(VERSION_OVERRIDE_ENV, raising=False)
    expected_version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    _check_wheel(project.build("wheel", str(tmp_path)), expected_version)
    version = "0.64.0+paired.2"
    monkeypatch.setenv(VERSION_OVERRIDE_ENV, version)
    _check_wheel(project.build("editable", str(tmp_path)), version, editable=True)
    archive = project.build("sdist", str(tmp_path))
    assert (ROOT / "VERSION").read_bytes() == original
    monkeypatch.delenv(VERSION_OVERRIDE_ENV)
    with tarfile.open(archive) as package:
        if sys.version_info >= (3, 12):
            package.extractall(tmp_path, filter="data")
        else:
            package.extractall(tmp_path)
    extracted = tmp_path / f"gfql-{version}"
    assert (extracted / "VERSION").read_text().strip() == version
    _check_wheel(ProjectBuilder(str(extracted)).build("wheel", str(tmp_path)), version)
