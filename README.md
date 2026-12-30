# GFQL

<img align="right" width="165" src="https://raw.githubusercontent.com/graphistry/pygraphistry/3788aea923973c8b41eda48c7340fbbe46cce9ec/docs/source/gfql/_static/gfql-mascot.png" alt="GFQL mascot">

[![CI](https://github.com/graphistry/gfql/actions/workflows/ci.yml/badge.svg?branch=develop)](https://github.com/graphistry/gfql/actions/workflows/ci.yml?query=branch%3Adevelop)
[![License](https://img.shields.io/badge/License-BSD--3--Clause-blue.svg)](LICENSE)
[![GFQL docs](https://img.shields.io/badge/docs-GFQL-blue.svg)](https://pygraphistry.readthedocs.io/en/latest/gfql/index.html)
[![Graphistry Discord](https://img.shields.io/badge/Discord-Graphistry%20chat-5865F2.svg?logo=discord&logoColor=white)](https://discord.gg/JAnyW3JqCD)

**Query graphs directly in pandas and Polars.** Start with two dataframes, one
for nodes and one for edges. Write Cypher or compose a traversal in Python,
then use the results in your next dataframe operation.

[Explore the guide](https://pygraphistry.readthedocs.io/en/latest/gfql/about.html) ·
[Compare SQL, Cypher and GFQL](https://pygraphistry.readthedocs.io/en/latest/gfql/translate.html)

## Try it locally

Install from a checkout of this repository while the first release is in preparation.

```bash
python -m pip install .
# Or with Polars support:
python -m pip install '.[polars]'
```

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

In this graph both edges start at `a` and lead to `b` and `c`. The Cypher query returns
the target IDs. The Python traversal returns the matching edges.

### Working with PyGraphistry

The standalone package pairs with [PyGraphistry](https://github.com/graphistry/pygraphistry)
for query execution. This checkout pins `graphistry==0.63.2`. Use PyGraphistry
directly for visualization, uploads and remote queries.

`Graph` stores one native PyGraphistry graph. Use `Graph.from_graphistry()` and
`to_graphistry()` to wrap and unwrap it, `gfql(query, **options)` to run a local query
with PyGraphistry's options and engine semantics, and `get_degrees()` to compute degree
columns. `n`, `e`, `e_forward`, `e_reverse`, `e_undirected`, and `Chain` are the original
PyGraphistry AST objects.

### Frame ownership and mutation

- `Graph` borrows the `nodes` and `edges` frames at construction: it does not copy them on
  construction, and the `nodes` and `edges` properties return those borrowed input frames.
- `gfql()` and `get_degrees()` return new `Graph` wrappers and leave the source graph
  unchanged. They return new frames; PyGraphistry may copy, coerce, or materialize those
  frames depending on the engine and query, so do not assume result frames share storage
  with the inputs.
- PyGraphistry treats bound frames as immutable. Mutating them in place is unsupported
  and can invalidate cached or indexed state; rebind fresh frames instead.

### Backends and degree output

`gfql()` preserves the backend of the bound frames when called with an explicit engine; for
example, `engine="polars"` on Polars inputs returns Polars frames. `get_degrees()` has no
engine argument and follows PyGraphistry's legacy input-format resolution: on pinned
PyGraphistry 0.63.2, a Polars graph returns a pandas nodes frame. `Graph.get_degrees()`
returns that result unchanged.

## What is GFQL?

GFQL (Graph dataFrame Query Language) is an open-source embeddable graph query language for data scientists, analysts, and developers working with graph data. It combines the expressiveness of graph analytics with the performance of modern dataframe operations, enabling native in-memory large-scale columnar computing on graph structures. GFQL makes it easy to wrangle, transform, and analyze graph data using familiar dataframe-style operations while leveraging GPU acceleration for processing graphs with billions of edges.

**GFQL enables graph wrangling without requiring a graph database.** You can separate your storage tier (SQL databases, files, data lakes, or graph databases) from how your application or cluster handles graph operations like shaping, cleaning, pattern searching, algorithmic enrichments, and visualization. Work directly with your existing data infrastructure.

GFQL is trusted by banks, startups, security teams, and every Graphistry user for mission-critical graph analytics and investigation workflows.

## Top Features

- **Embeddable Graph Queries**: Write expressive graph traversals and pattern matching queries that can be embedded directly in your Python workflows
- **Dataframe-Native Operations**: Leverage familiar dataframe APIs ([Pandas](https://pandas.pydata.org/), cuDF, [Apache Arrow](https://arrow.apache.org/)) for graph computations with seamless integration. Apache Arrow provides faster & safer data that works with most DBs and data platforms
- **GPU-Accelerated Performance**: Process massive graphs with billions of edges using GPU acceleration for unprecedented speed. Part of the [NVIDIA Rapids](https://rapids.ai/) ecosystem for vectorized GPU columnar engine mode on GPUs
- **Columnar Computing**: Efficient in-memory columnar storage and operations optimized for modern analytics workloads. Vectorized CPU columnar engine mode on CPUs via [Pandas](https://pandas.pydata.org/) and GPU mode via [NVIDIA Rapids](https://rapids.ai/)
- **Open Source & Extensible**: Fully open source with extensible architecture for custom graph operations and integrations
- **Rich Connector Ecosystem**: Seamlessly integrate with your existing data infrastructure without requiring a graph database:

  | Category | Connector Tutorials |
  |----------|---------------------|
  | **Data Platforms, SQL & Logs** | <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/databricks_pyspark/graphistry-notebook-dashboard.html"><img src="https://img.shields.io/badge/Databricks-FF3621?style=flat&logo=databricks&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/splunk/splunk_demo_public.html"><img src="https://img.shields.io/badge/Splunk-000000?style=flat&logo=splunk&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/sql/postgres.html"><img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/microsoft/kusto/graphistry_ADX_kusto_demo.html"><img src="https://img.shields.io/badge/Azure_Data_Explorer_(Kusto)-0078D4?style=flat&logo=microsoftazure&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/spanner/google_spanner_finance_graph.html"><img src="https://img.shields.io/badge/Google_Cloud_Spanner-4285F4?style=flat&logo=googlecloud&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/upload_csv_miniapp.html"><img src="https://img.shields.io/badge/CSV-217346?style=flat&logo=microsoftexcel&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/gfql/loading_graph_data.html"><img src="https://img.shields.io/badge/Parquet-50ABF1?style=flat&logo=apache&logoColor=white"></a> |
  | **Graph Databases** | <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/neo4j/official/graphistry_bolt_tutorial_public.html"><img src="https://img.shields.io/badge/Neo4j-4581C3?style=flat&logo=neo4j&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/neptune/neptune_cypher_viz_using_bolt.html"><img src="https://img.shields.io/badge/Amazon_Neptune-FF9900?style=flat&logo=amazonaws&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/tigergraph/tigergraph_pygraphistry_bindings.html"><img src="https://img.shields.io/badge/TigerGraph-FF6600?style=flat"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/arango/arango_tutorial.html"><img src="https://img.shields.io/badge/ArangoDB-DDE072?style=flat&logo=arangodb&logoColor=black"></a> <a href="https://github.com/graphistry/pygraphistry/blob/develop/demos/demos_databases_apis/memgraph/visualizing_iam_dataset.ipynb"><img src="https://img.shields.io/badge/Memgraph-DD2222?style=flat"></a> |
  | **Python Tools & Libraries** | <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/gpu_rapids/part_i_cpu_pandas.html"><img src="https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/performance.html"><img src="https://img.shields.io/badge/Apache_Arrow-000000?style=flat&logo=apachearrow&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/gpu_rapids/cugraph.html"><img src="https://img.shields.io/badge/NVIDIA_RAPIDS-76B900?style=flat&logo=nvidia&logoColor=white"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/networkx/networkx.html"><img src="https://img.shields.io/badge/NetworkX-013243?style=flat"></a> <a href="https://pygraphistry.readthedocs.io/en/latest/demos/demos_databases_apis/graphviz/graphviz.html"><img src="https://img.shields.io/badge/Graphviz-2A2A2A?style=flat&logo=graphviz&logoColor=white"></a> |

  *<a href="https://pygraphistry.readthedocs.io/en/latest/notebooks/plugins.connectors.html">View all connectors →</a>*

## Community

Join the [Graphistry Community Discord](https://discord.gg/JAnyW3JqCD) in
`#gfql` to share a query or ask for help. For reproducible bugs and feature
ideas, [search or open an issue](https://github.com/graphistry/gfql/issues).

## Next Steps

- [Develop GFQL](DEVELOP.md) — set up the package, trace a query and test a sibling PyGraphistry checkout.
- [Contribute](CONTRIBUTING.md) — report problems and prepare a pull request.

- [SQL/Cypher/GFQL Translation Guide](https://pygraphistry.readthedocs.io/en/latest/gfql/translate.html) - Compare GFQL with SQL and Cypher query languages
- [GFQL Documentation](https://pygraphistry.readthedocs.io/en/latest/gfql/overview.html) - Complete guide in the PyGraphistry Read the Docs
- [PyGraphistry GitHub Repository](https://github.com/graphistry/pygraphistry) - Main project repository with GFQL implementation
- [Contributing to GFQL](https://github.com/graphistry/pygraphistry/blob/master/CONTRIBUTING.md#contributing-to-gfql) - Public contributions and our approach to testing and research collaboration.
- [2B Edge Graph GPU Result](https://www.linkedin.com/posts/graphistry_at-graph-the-planet-2025-we-showed-gfql-activity-7341259182924304385-F8XF?utm_source=share&utm_medium=member_android&rcm=ACoAAAPO5vIBimmdPlYKpPDVS8xKMWdcgjz403A) - 2025 LinkedIn post about GFQL's 2 billion edge graph GPU performance
- [What is Graph Intelligence?](https://gradientflow.com/what-is-graph-intelligence/) - 2022 article by Ben Lorica at Gradient Flow on graph intelligence in the compute tier
