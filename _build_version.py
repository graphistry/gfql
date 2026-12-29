"""Build-time version normalization and dependency metadata for GFQL."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Mapping, Optional, TypedDict

from packaging.version import InvalidVersion, Version

VERSION_FILE = Path(__file__).resolve().with_name("VERSION")
VERSION_OVERRIDE_ENV = "GFQL_RELEASE_VERSION"


class PackageMetadata(TypedDict):
    version: str
    install_requires: list[str]
    extras_require: dict[str, list[str]]


def normalize_version(raw: str) -> str:
    """Return a normalized PEP 440 version or fail closed."""
    text = raw.strip()
    if not text:
        raise ValueError("VERSION must not be empty")
    try:
        return str(Version(text))
    except InvalidVersion as error:
        raise ValueError(f"invalid release version: {text!r}") from error


def release_version(
    path: Path = VERSION_FILE,
    environ: Optional[Mapping[str, str]] = None,
) -> str:
    """Read the release version, allowing a paired-development override."""
    source = os.environ if environ is None else environ
    if VERSION_OVERRIDE_ENV in source:
        return normalize_version(source[VERSION_OVERRIDE_ENV])
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as error:
        raise RuntimeError(f"cannot read release version from {path}") from error
    return normalize_version(raw)


def package_metadata(
    path: Path = VERSION_FILE,
    environ: Optional[Mapping[str, str]] = None,
) -> PackageMetadata:
    version = release_version(path, environ=environ)
    return {
        "version": version,
        "install_requires": [f"graphistry=={version}"],
        "extras_require": {
            "polars": [f"graphistry[polars]=={version}"],
            "test": ["mypy", "packaging>=23", "pytest", "ruff", "setuptools>=77"],
        },
    }
