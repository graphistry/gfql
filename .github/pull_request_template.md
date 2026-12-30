## Summary

- [ ] Linked issue(s): `Closes #...` (or `Refs #...`)
- [ ] Checked for existing issues, active contributor notes (~7 days), and open PRs on this topic before starting (or explained why picking up a stalled/incomplete item or proposing an alternate approach)
- [ ] Scope is explicit (non-goals included when relevant); core code is focused, with larger tests, infrastructure, or documentation explained where needed
- [ ] Base branch: `develop` for features and fixes; the preceding branch for stacked PRs; `main` only for a maintainer hotfix, with a `Hotfix: <reason>` line in this description
- [ ] AI assistance: this pull request was written with the help of an AI coding agent (yes / no, and which)
- [ ] In English, our shared working language (machine translation is fine)

Why are you contributing? Optional — remove if you prefer not to share.

> _your answer (optional)_

## Validation

Paste the commands you ran and the last lines of their output (not just a tick).

- [ ] `python -m ruff check .` and `git diff --check` pass
- [ ] `python -m mypy src` passes
- [ ] Proof that the named test (`path::test_name`) failed before and passes after this change; and `python -m pytest -q` passes
- [ ] `CHANGELOG.md` has a line for this change under `[Development]` (or "n/a" for internal-only changes)
- [ ] Engines tested (`src/gfql/`, `tests/`): pandas, Polars eager, and `polars.LazyFrame` (or "n/a" for docs/tooling-only)
- [ ] Used synthetic examples and reviewed any AI-assisted changes

## Conditional sections (fill only what applies; write "n/a" for the rest)

- **Tooling / packaging changes:** Use declarative config or direct Python APIs where possible; for packaging changes verify exact `graphistry==V` and `graphistry[polars]==V` pins, license, and `py.typed`.
- **GPU scope (`cuDF` / `polars-gpu`):** CPU-only, or ran `python -m pytest -q -m gpu tests/test_gpu.py` on hardware and attached device/version/control/skip evidence per [the GPU guide](https://github.com/graphistry/pygraphistry/blob/develop/docs/contributing/gfql-gpu-colab.md).
- **GFQL query / conformance (`tck-gfql`) / performance:** For query or hot-path changes, include a short concrete query example in PR + `CHANGELOG.md`, `tck-gfql` xfail-flip count, and before/after measurements on the changed case + two controls per [PyGraphistry benchmarks](https://github.com/graphistry/pygraphistry/blob/3788aea923973c8b41eda48c7340fbbe46cce9ec/benchmarks/gfql/README.md#contributor-before-and-after-recipe).
