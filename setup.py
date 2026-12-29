"""Setuptools metadata for the standalone GFQL package."""
from __future__ import annotations

import os
import sys
from pathlib import Path

from setuptools import find_packages, setup
from setuptools.command.sdist import sdist as _sdist

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from _build_version import package_metadata  # noqa: E402


class SdistCommand(_sdist):
    """Persist the effective version in the sdist without touching the checkout."""

    def make_release_tree(self, base_dir: str, files: list[str]) -> None:
        super().make_release_tree(base_dir, files)
        target = Path(base_dir) / "VERSION"
        if target.exists() or target.is_symlink():
            target.unlink()
        target.write_text(package_metadata()["version"] + "\n", encoding="utf-8")


def main() -> None:
    os.chdir(ROOT)
    metadata = package_metadata()
    setup(
        name="gfql",
        cmdclass={"sdist": SdistCommand},
        version=metadata["version"],
        description="Embeddable Graph dataFrame Query Language",
        long_description=(ROOT / "README.md").read_text(encoding="utf-8"),
        long_description_content_type="text/markdown",
        license_expression="BSD-3-Clause",
        license_files=["LICENSE"],
        python_requires=">=3.8",
        package_dir={"": "src"},
        packages=find_packages(where="src"),
        package_data={"gfql": ["py.typed"]},
        include_package_data=True,
        install_requires=metadata["install_requires"],
        extras_require=metadata["extras_require"],
        classifiers=[
            "Development Status :: 3 - Alpha",
            "Intended Audience :: Developers",
            "Intended Audience :: Science/Research",
            "Operating System :: OS Independent",
            "Programming Language :: Python :: 3 :: Only",
            "Topic :: Scientific/Engineering :: Information Analysis",
        ],
        project_urls={
            "Homepage": "https://github.com/graphistry/gfql",
            "Repository": "https://github.com/graphistry/gfql",
            "Documentation": "https://pygraphistry.readthedocs.io/en/latest/gfql/index.html",
            "Issues": "https://github.com/graphistry/gfql/issues",
        },
    )


if __name__ == "__main__":
    main()
