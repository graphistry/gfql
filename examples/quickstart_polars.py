"""Run the standalone GFQL quickstart on native Polars frames."""
from __future__ import annotations

import polars as pl

from gfql import Graph, e_forward, n


def main() -> None:
    nodes = pl.DataFrame({"id": ["a", "b", "c"]})
    edges = pl.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
    graph = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")
    print(graph.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target", engine="polars").nodes)
    print(graph.gfql([n({"id": "a"}), e_forward(), n()], engine="polars").edges)
    print(graph.get_degrees().nodes)


if __name__ == "__main__":
    main()
