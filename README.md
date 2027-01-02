# GFQL

<img align="right" width="165" src="https://raw.githubusercontent.com/graphistry/pygraphistry/3788aea923973c8b41eda48c7340fbbe46cce9ec/docs/source/gfql/_static/gfql-mascot.png" alt="GFQL mascot">

[![Graphistry Discord](https://img.shields.io/badge/Discord-Graphistry%20chat-5865F2.svg?logo=discord&logoColor=white)](https://discord.gg/JAnyW3JqCD)
[![PyPI](https://img.shields.io/pypi/v/gfql.svg)](https://pypi.org/project/gfql/)
[![Python](https://img.shields.io/pypi/pyversions/gfql.svg)](https://pypi.org/project/gfql/)
[![CI](https://github.com/graphistry/gfql/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/graphistry/gfql/actions/workflows/ci.yml?query=branch%3Amain)
[![GFQL docs](https://img.shields.io/badge/docs-GFQL-blue.svg)](https://docs.gfql.org/en/latest/)
[![License](https://img.shields.io/badge/License-BSD--3--Clause-blue.svg)](https://github.com/graphistry/gfql/blob/main/LICENSE)

**Run graph queries and algorithms on dataframes from 20 edges to nearly 2 billion.**
GFQL turns Cypher and Python queries into vectorized CPU or GPU operations
on pandas, Polars and cuDF dataframes.

In [single-machine benchmarks](https://docs.gfql.org/en/latest/gfql/benchmark_graphframes.html),
a one-hop query on CPU took under a second on 117 million edges and a few seconds
on 1.8 billion. GPU PageRank finished in seconds on the 117-million-edge graph.

[Quickstart](https://docs.gfql.org/en/latest/gfql/quickstart.html) ·
[GFQL guide](https://docs.gfql.org/en/latest/gfql/about.html) ·
[Compare SQL, Cypher, and GFQL](https://docs.gfql.org/en/latest/gfql/translate.html)

## Install

Run `pip install gfql` or `uv add gfql`. Local queries need no graph database or Graphistry account.

## Quickstart

### Pandas

```python
import pandas as pd
from gfql import Graph, e_forward, n

nodes = pd.DataFrame({"id": ["a", "b", "c"]})
edges = pd.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
g = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")

print(g.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target").nodes)
print(g.gfql([n({"id": "a"}), e_forward(), n()]).edges)
print(g.get_degrees().nodes)
```

Both edges start at `a` and reach `b` and `c`. The Cypher query returns the
target IDs. The Python traversal returns the matching edges. `get_degrees()` adds
degree columns to the nodes frame.

### Polars

Run `pip install "gfql[polars]"` or `uv add "gfql[polars]"`.

```python
import polars as pl
from gfql import Graph, e_forward, n

nodes = pl.DataFrame({"id": ["a", "b", "c"]})
edges = pl.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
g = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")

print(g.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target", engine="polars").nodes)
print(g.gfql([n({"id": "a"}), e_forward(), n()], engine="polars").edges)
print(g.get_degrees().nodes)
```

`Graph` also accepts `polars.LazyFrame` inputs.

## Optional installs

### Optional algorithm plugins

Install forwarded extras to run `CALL graphistry.<backend>.*` algorithms directly
inside GFQL queries:

```bash
pip install "gfql[graphblas,igraph,networkx,networkit]"
# or with uv:
uv add "gfql[graphblas,igraph,networkx,networkit]"
```

### NVIDIA GPU (`cuDF` and `polars-gpu`)

On CUDA systems, install [NVIDIA RAPIDS](https://docs.rapids.ai/install/) alongside
`gfql`, or run inside a RAPIDS container. `polars-gpu` requires `gfql[polars]`,
`cudf`, and `cudf-polars`; add `cugraph` for GPU graph algorithms:

```bash
# cuDF on GPU (CUDA 12; use -cu13 for CUDA 13)
pip install --extra-index-url=https://pypi.nvidia.com gfql cudf-cu12

# Polars GPU (cudf_polars + cuDF) and optional cuGraph algorithms
pip install --extra-index-url=https://pypi.nvidia.com \
  "gfql[polars]" cudf-cu12 cudf-polars-cu12 cugraph-cu12
```

In containers or conda environments that already provide matching dependencies,
install with `pip install --no-deps gfql`. See the
[Quickstart](https://docs.gfql.org/en/latest/gfql/quickstart.html) for all backend
and plugin flows.

## Working with PyGraphistry

The `gfql` package pairs with the matching version of
[PyGraphistry](https://github.com/graphistry/pygraphistry) for query execution.
Most GFQL language guides, algorithm docs, and connector tutorials live in
PyGraphistry and publish together at
[docs.gfql.org](https://docs.gfql.org/en/latest/).

`Graph` wraps one PyGraphistry graph:

- `Graph.from_graphistry(g)` and `graph.to_graphistry()` convert between `Graph`
  and a PyGraphistry `Plottable` without copying data.
- `graph.gfql(query, **options)` runs a local Cypher or Python GFQL query with
  PyGraphistry's engine options.
- `graph.get_degrees()` returns a new `Graph` whose nodes frame includes degree
  columns.
- `n`, `e`, `e_forward`, `e_reverse`, `e_undirected`, and `Chain` are re-exported
  directly from PyGraphistry.

### Frame ownership and backends

- `Graph` borrows the input `nodes` and `edges` frames without copying them.
  Treat bound frames as immutable and rebind fresh frames instead of mutating
  them in place.
- `gfql()` and `get_degrees()` return new `Graph` wrappers and leave the input
  graph unchanged.
- `gfql()` preserves the backend of the bound frames when you pass an explicit
  engine such as `engine="polars"` or `engine="cudf"`. `get_degrees()` follows
  PyGraphistry's backend resolution and currently returns a pandas nodes frame
  even for Polars inputs.

## Community and docs

- **GitHub stars:** If GFQL helps your work, star both
  [graphistry/gfql](https://github.com/graphistry/gfql) and
  [graphistry/pygraphistry](https://github.com/graphistry/pygraphistry), where
  much of the GFQL core engine and active development live today.
- **Discord:** Join the [Graphistry Community Discord](https://discord.gg/JAnyW3JqCD)
  in `#gfql` to share a query or ask for help.
- **Issues:** [Search or open an issue](https://github.com/graphistry/gfql/issues)
  for packaging, API, or quickstart issues (engine and compiler issues belong in
  [PyGraphistry](https://github.com/graphistry/pygraphistry/issues)).
- **Docs:** [GFQL Documentation](https://docs.gfql.org/en/latest/) ·
  [SQL/Cypher/GFQL Translation Guide](https://docs.gfql.org/en/latest/gfql/translate.html) ·
  [Connector Tutorials](https://pygraphistry.readthedocs.io/en/latest/notebooks/plugins.connectors.html)
- **Contributing:** [Develop GFQL](https://github.com/graphistry/gfql/blob/main/DEVELOP.md) ·
  [Contribute](https://github.com/graphistry/gfql/blob/main/CONTRIBUTING.md) ·
  [Changelog](https://github.com/graphistry/gfql/blob/main/CHANGELOG.md)
