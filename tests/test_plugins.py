"""Integration tests for forwarded GFQL algorithm plugin extras.

Run with:
    python -m pytest -q -m plugins tests/test_plugins.py
"""
from __future__ import annotations

import pandas as pd
import pytest

from gfql import Graph

pytestmark = pytest.mark.plugins


def _sample_graph() -> Graph:
    nodes = pd.DataFrame({"id": ["a", "b", "c"]})
    edges = pd.DataFrame({"src": ["a", "b", "c"], "dst": ["b", "c", "a"]})
    return Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")


@pytest.mark.parametrize(
    ("query", "value_col"),
    [
        ("CALL graphistry.graphblas.pagerank() YIELD nodeId, pagerank RETURN nodeId, pagerank", "pagerank"),
        ("CALL graphistry.igraph.pagerank() YIELD nodeId, pagerank RETURN nodeId, pagerank", "pagerank"),
        ("CALL graphistry.networkit.pagerank() YIELD nodeId, pagerank RETURN nodeId, pagerank", "pagerank"),
        (
            "CALL graphistry.nx.connected_components({directed: false, out_col: 'comp'}) "
            "YIELD nodeId, comp RETURN nodeId, comp",
            "comp",
        ),
    ],
)
def test_forwarded_plugin_cypher_call(query: str, value_col: str) -> None:
    result = _sample_graph().gfql(query)
    assert result.nodes is not None
    assert sorted(result.nodes["nodeId"].tolist()) == ["a", "b", "c"]
    assert value_col in result.nodes.columns
    assert result.nodes[value_col].notna().all()
