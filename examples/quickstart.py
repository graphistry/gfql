"""Run the standalone GFQL quickstart on pandas frames."""
from __future__ import annotations

import pandas as pd

from gfql import Graph, e_forward, n


def main() -> None:
    nodes = pd.DataFrame({"id": ["a", "b", "c"]})
    edges = pd.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
    graph = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")
    print(graph.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target").nodes)
    print(graph.gfql([n({"id": "a"}), e_forward(), n()]).edges)
    print(graph.get_degrees().nodes)


if __name__ == "__main__":
    main()
