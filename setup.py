"""Bind Graphistry requirements to the effective GFQL release."""
from __future__ import annotations

import sys
from pathlib import Path

from setuptools import setup
from setuptools.command.sdist import sdist

# Isolated PEP 517 builds need the build helper on the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _build_version import release_version  # noqa: E402

version = release_version()
FORWARDED_EXTRAS = ("polars", "graphblas", "igraph", "networkx", "networkit")


class SdistCommand(sdist):
    """Rebuilding the archive must not require the original release environment."""

    def make_release_tree(self, base_dir: str, files: list[str]) -> None:
        super().make_release_tree(base_dir, files)
        target = Path(base_dir) / "VERSION"
        # setuptools may hard-link the checkout file into the release tree.
        target.unlink(missing_ok=True)
        target.write_text(version + "\n", encoding="utf-8")


setup(
    cmdclass={"sdist": SdistCommand},
    version=version,
    install_requires=[f"graphistry=={version}"],
    extras_require={
        **{extra: [f"graphistry[{extra}]=={version}"] for extra in FORWARDED_EXTRAS},
        "test": ["build", "mypy", "packaging>=23", "pytest", "ruff", "setuptools>=77", "wheel"],
    },
)
