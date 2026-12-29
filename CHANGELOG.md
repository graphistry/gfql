# GFQL changelog

Record user-visible changes to the standalone package here.
See [PyGraphistry's changelog](https://github.com/graphistry/pygraphistry/blob/develop/CHANGELOG.md)
for engine changes.

The changelog format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) and all GFQL package breaking changes are explicitly noted here.

## [Development]
<!-- Do Not Erase This Section - Used for tracking unreleased changes -->

### Added

- Construct a local `Graph` from dataframes, run Cypher or native GFQL queries,
  and read the result frames. See the [pandas](examples/quickstart.py) and
  [Polars](examples/quickstart_polars.py) examples.
