# GFQL

<img align="right" width="165" src="https://raw.githubusercontent.com/graphistry/pygraphistry/3788aea923973c8b41eda48c7340fbbe46cce9ec/docs/source/gfql/_static/gfql-mascot.png" alt="GFQL mascot">

[![PyPI](https://img.shields.io/pypi/v/gfql.svg)](https://pypi.org/project/gfql/)
[![Python](https://img.shields.io/pypi/pyversions/gfql.svg)](https://pypi.org/project/gfql/)
[![CI](https://github.com/graphistry/gfql/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/graphistry/gfql/actions/workflows/ci.yml?query=branch%3Amain)
[![GFQL docs](https://img.shields.io/badge/docs-GFQL-blue.svg)](https://gfql.readthedocs.io/en/latest/)
[![License](https://img.shields.io/badge/License-BSD--3--Clause-blue.svg)](https://github.com/graphistry/gfql/blob/main/LICENSE)
[![Graphistry Discord](https://img.shields.io/badge/Discord-Graphistry%20chat-5865F2.svg?logo=discord&logoColor=white)](https://discord.gg/JAnyW3JqCD)

**Query graphs directly in pandas, Polars, and cuDF.** Start with two dataframes,
one for nodes and one for edges. Run Cypher or Python graph traversals, then pass
the result frames straight to your next dataframe operation.

[Explore the guide](https://gfql.readthedocs.io/en/latest/gfql/about.html) ·
[Quickstart](https://gfql.readthedocs.io/en/latest/quickstart.html) ·
[Compare SQL, Cypher, and GFQL](https://gfql.readthedocs.io/en/latest/gfql/translate.html)

## Install

```bash
pip install gfql

# With Polars support (Python 3.9+):
pip install "gfql[polars]"
```

On NVIDIA GPUs with [RAPIDS](https://rapids.ai/), `Graph` also accepts `cuDF`
dataframes and runs `polars` queries with `cudf_polars`.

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

## Working with PyGraphistry

The `gfql` package pairs with the matching version of
[PyGraphistry](https://github.com/graphistry/pygraphistry) for query execution.
Use PyGraphistry directly when you need visualization, server uploads, or remote
queries.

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
  engine such as `engine="polars"`. `get_degrees()` follows PyGraphistry's
  backend resolution and currently returns a pandas nodes frame even for Polars
  inputs.

## What is GFQL?

GFQL (Graph dataFrame Query Language) is an open-source embeddable graph query
language for Python data workflows. It runs graph traversals, pattern matching,
and Cypher directly on in-memory columnar dataframes without requiring a separate
graph database.

Keep your data in SQL databases, Parquet files, data lakes, or graph stores. Load
the tables you need into pandas, Polars, or cuDF, run GFQL queries in-process,
and pass the results straight to analytics, ML, or visualization code.

## Features

- **Embeddable graph queries:** Write Cypher or Python traversals directly inside
  your Python scripts, notebooks, and services.
- **Dataframe-native execution:** Query [pandas](https://pandas.pydata.org/),
  [Polars](https://pola.rs/), [cuDF](https://rapids.ai/), and
  [Apache Arrow](https://arrow.apache.org/) tables without leaving the dataframe
  ecosystem.
- **CPU and GPU engines:** Run vectorized CPU execution on pandas and Polars, or
  scale to billion-edge graphs on NVIDIA GPUs with
  [NVIDIA RAPIDS](https://rapids.ai/).
- **Open source:** BSD-3-Clause licensed with strict public typing (`py.typed`).
- **Connector tutorials:** Load graph tables from data platforms, SQL engines,
  and graph databases via PyGraphistry:

  | Category | Connector Tutorials |
  |----------|---------------------|
  | **Data Platforms, SQL & Logs** | <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/databricks_pyspark/graphistry-notebook-dashboard.html"><img src="https://img.shields.io/badge/Databricks-FF3621?style=flat&logo=databricks&logoColor=white" alt="Databricks"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/splunk/splunk_demo_public.html"><img src="https://img.shields.io/badge/Splunk-000000?style=flat&logo=splunk&logoColor=white" alt="Splunk"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/sql/postgres.html"><img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white" alt="PostgreSQL"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/microsoft/kusto/graphistry_ADX_kusto_demo.html"><img src="https://img.shields.io/badge/Azure_Data_Explorer_(Kusto)-0078D4?style=flat&logo=microsoftazure&logoColor=white" alt="Azure Data Explorer"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/spanner/google_spanner_finance_graph.html"><img src="https://img.shields.io/badge/Google_Cloud_Spanner-4285F4?style=flat&logo=googlecloud&logoColor=white" alt="Google Cloud Spanner"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/upload_csv_miniapp.html"><img src="https://img.shields.io/badge/CSV-217346?style=flat&logo=microsoftexcel&logoColor=white" alt="CSV"></a> <a href="https://gfql.readthedocs.io/en/latest/gfql/loading_graph_data.html"><img src="https://img.shields.io/badge/Parquet-50ABF1?style=flat&logo=apache&logoColor=white" alt="Parquet"></a> |
  | **Graph Databases** | <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/neo4j/official/graphistry_bolt_tutorial_public.html"><img src="https://img.shields.io/badge/Neo4j-4581C3?style=flat&logo=neo4j&logoColor=white" alt="Neo4j"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/neptune/neptune_cypher_viz_using_bolt.html"><img src="https://img.shields.io/badge/Amazon_Neptune-FF9900?style=flat&logo=amazonaws&logoColor=white" alt="Amazon Neptune"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/tigergraph/tigergraph_pygraphistry_bindings.html"><img src="https://img.shields.io/badge/TigerGraph-FF6600?style=flat" alt="TigerGraph"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/arango/arango_tutorial.html"><img src="https://img.shields.io/badge/ArangoDB-DDE072?style=flat&logo=arangodb&logoColor=black" alt="ArangoDB"></a> <a href="https://github.com/graphistry/pygraphistry/blob/develop/demos/demos_databases_apis/memgraph/visualizing_iam_dataset.ipynb"><img src="https://img.shields.io/badge/Memgraph-DD2222?style=flat" alt="Memgraph"></a> |
  | **Python Tools & Libraries** | <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/gpu_rapids/part_i_cpu_pandas.html"><img src="https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white" alt="Pandas"></a> <a href="https://gfql.readthedocs.io/en/latest/quickstart.html"><img src="https://img.shields.io/badge/Polars-CD792C?style=flat&logo=polars&logoColor=white" alt="Polars"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/performance.html"><img src="https://img.shields.io/badge/Apache_Arrow-000000?style=flat&logo=apachearrow&logoColor=white" alt="Apache Arrow"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/gpu_rapids/cugraph.html"><img src="https://img.shields.io/badge/NVIDIA_RAPIDS-76B900?style=flat&logo=nvidia&logoColor=white" alt="NVIDIA RAPIDS"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/networkx/networkx.html"><img src="https://img.shields.io/badge/NetworkX-013243?style=flat&logo=networkx&logoColor=white" alt="NetworkX"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/graphviz/graphviz.html"><img src="https://img.shields.io/badge/Graphviz-2A2A2A?style=flat&logo=graphviz&logoColor=white" alt="Graphviz"></a> |

  *<a href="https://pygraphistry.readthedocs.io/en/latest/notebooks/plugins.connectors.html">View all connectors →</a>*

## Community

Join the [Graphistry Community Discord](https://discord.gg/JAnyW3JqCD) in
`#gfql` to share a query or ask for help. For reproducible bugs and feature
ideas, [search or open an issue](https://github.com/graphistry/gfql/issues).

## Next Steps

- [GFQL Documentation](https://gfql.readthedocs.io/en/latest/) — Guides, Cypher reference, and examples
- [SQL/Cypher/GFQL Translation Guide](https://gfql.readthedocs.io/en/latest/gfql/translate.html) — Compare GFQL with SQL and Cypher
- [Develop GFQL](https://github.com/graphistry/gfql/blob/main/DEVELOP.md) — Set up a local checkout, trace queries, and test a sibling PyGraphistry branch
- [Contribute](https://github.com/graphistry/gfql/blob/main/CONTRIBUTING.md) — Report bugs and prepare pull requests
- [Changelog](https://github.com/graphistry/gfql/blob/main/CHANGELOG.md) — Release history for the `gfql` package
- [PyGraphistry GitHub Repository](https://github.com/graphistry/pygraphistry) — Engine implementation and GPU visual graph analytics
- [2B Edge Graph GPU Result](https://www.linkedin.com/posts/graphistry_at-graph-the-planet-2025-we-showed-gfql-activity-7341259182924304385-F8XF?utm_source=share&utm_medium=member_android&rcm=ACoAAAPO5vIBimmdPlYKpPDVS8xKMWdcgjz403A) — Graph the Planet 2025 post on 2-billion-edge GPU execution
- [What is Graph Intelligence?](https://gradientflow.com/what-is-graph-intelligence/) — Ben Lorica on graph intelligence in the compute tier
