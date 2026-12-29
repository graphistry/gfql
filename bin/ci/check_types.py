"""Run PyGraphistry's guard without copying its rules or accepting a baseline.

Usage: python bin/ci/check_types.py ../pygraphistry
Use the checkout pinned in .github/workflows/ci.yml.
"""
import sys
from pathlib import Path


def main() -> int:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "bin/ci"))
    import ci_type_hygiene_guard as guard

    root = Path(__file__).resolve().parents[2] / "src/gfql"
    if not (root / "__init__.py").is_file() or not guard.iter_source_files(str(root)):
        raise SystemExit(f"Missing package under {root}")
    _, groups = guard.collect(str(root))
    findings = [item for group in groups.values() for item in group]
    for item in findings:
        print(f"{item.path}:{item.line}: {item.check}: {item.message}")
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
