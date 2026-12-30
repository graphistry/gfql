# GFQL changelog

Record user-visible changes to the standalone package here.
See [PyGraphistry's changelog](https://github.com/graphistry/pygraphistry/blob/develop/CHANGELOG.md)
for engine changes.

The changelog format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) and all GFQL package breaking changes are explicitly noted here.

## [Development]
<!-- Do Not Erase This Section - Used for tracking unreleased changes -->

### Added

- Bump paired release target to `0.63.3`, update documentation links to `https://gfql.readthedocs.io/en/latest/`, and add the OIDC Trusted Publishing release workflow (`.github/workflows/publish-pypi.yml`) matching PyGraphistry's provenance attestation, TestPyPI-first, and `pypi-release` approval gate.
- Harden CI and Read the Docs with hashed `uv` bootstrap (`requirements/uv.lock`), committed hashed lockfiles (`requirements/rtd-py3.12.lock`, `requirements/zizmor-py3.12.lock`), per-version hashed test locks (`bin/generate-lockfiles.sh`), and a 6-day dependency cooldown across `pyproject.toml`, GitHub Actions, and Dependabot.
- Support `polars.LazyFrame` inputs in `Graph` tests and CI alongside pandas and eager Polars, add opt-in `pytest -m gpu` tests for `cuDF` and `polars-gpu`, and tighten `Graph` / `Graph.from_graphistry` runtime validation to real dataframe and `PlotterBase` types.
- Construct a local `Graph` from dataframes, run Cypher or native GFQL queries,
  and read the result frames. See the [pandas](examples/quickstart.py) and
  [Polars](examples/quickstart_polars.py) examples.
