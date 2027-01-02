# GFQL changelog

Record user-visible changes to the standalone `gfql` package here.
See [PyGraphistry's changelog](https://github.com/graphistry/pygraphistry/blob/master/CHANGELOG.md)
for query engine changes.

The changelog format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html),
and each release pairs with the matching `graphistry` version.

## [Development]
<!-- Do Not Erase This Section - Used for tracking unreleased changes -->

### Added

- The README and docs link to an interactive graph that compares one-hop and two-hop Cypher results without an install.

## [0.63.4] - 2026-12-31

### Added

- Standalone `gfql` package wrapping local PyGraphistry graphs with `Graph`, `Graph.from_graphistry()`, `Graph.to_graphistry()`, `gfql()`, `get_degrees()`, and re-exported chain constructors (`n`, `e`, `e_forward`, `e_reverse`, `e_undirected`, `Chain`).
- Support for pandas, eager Polars, `polars.LazyFrame`, and NVIDIA RAPIDS `cuDF` / `polars-gpu` inputs, with strict public typing (`py.typed`).
- Forwarded optional algorithm plugin extras (`gfql[graphblas]`, `gfql[igraph]`, `gfql[networkx]`, `gfql[networkit]`) pinned to the matching `graphistry` release.
- Standalone Read the Docs site at `https://gfql.readthedocs.io/en/latest/` with pandas and Polars quickstart examples.
- Automated PyPI and TestPyPI publishing via OIDC Trusted Publishing with build provenance attestations.
