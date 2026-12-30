"""Opt-in GPU integration tests for standalone GFQL (cuDF and polars-gpu).

Run explicitly on GPU hardware with:
    python -m pytest -q -m gpu tests/test_gpu.py

Skipped by default in CPU CI (see pyproject.toml addopts). Never count a skipped
GPU run as evidence of GPU support.
"""
from __future__ import annotations

from typing import Any

import pandas as pd
import pytest

from gfql import Graph, e_forward, n

pytestmark = pytest.mark.gpu


def _cpu_control() -> tuple[list[str], list[tuple[str, str]]]:
    nodes = pd.DataFrame({"id": ["a", "b", "c"]})
    edges = pd.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
    g = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")
    cypher = g.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target", engine="pandas").nodes
    chain = g.gfql([n({"id": "a"}), e_forward(), n()], engine="pandas").edges
    assert cypher is not None and chain is not None
    return (
        sorted(cypher["target"].to_list()),
        sorted(zip(chain["src"].to_list(), chain["dst"].to_list())),
    )


def test_cudf_standalone_matches_cpu_control() -> None:
    cudf: Any = pytest.importorskip("cudf")
    expected_targets, expected_edges = _cpu_control()

    nodes = cudf.DataFrame({"id": ["a", "b", "c"]})
    edges = cudf.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
    graph = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")
    assert isinstance(graph.nodes, cudf.DataFrame)
    assert isinstance(graph.edges, cudf.DataFrame)

    cypher = graph.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target", engine="cudf").nodes
    assert isinstance(cypher, cudf.DataFrame)
    assert sorted(cypher["target"].to_pandas().to_list()) == expected_targets

    chain = graph.gfql([n({"id": "a"}), e_forward(), n()], engine="cudf").edges
    assert isinstance(chain, cudf.DataFrame)
    edges_pd = chain.to_pandas()
    assert sorted(zip(edges_pd["src"].to_list(), edges_pd["dst"].to_list())) == expected_edges


@pytest.mark.parametrize("lazy", [False, True])
def test_polars_gpu_standalone_matches_cpu_control(lazy: bool) -> None:
    pl: Any = pytest.importorskip("polars")
    pytest.importorskip("cudf_polars")
    expected_targets, expected_edges = _cpu_control()

    nodes_df = pl.DataFrame({"id": ["a", "b", "c"]})
    edges_df = pl.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
    nodes: Any = nodes_df.lazy() if lazy else nodes_df
    edges: Any = edges_df.lazy() if lazy else edges_df

    # Prove cudf_polars GPU engine actually executes without silent CPU fallback.
    gpu_engine = pl.GPUEngine(raise_on_fail=True)
    probe = nodes_df.lazy().select(pl.col("id")).collect(engine=gpu_engine)
    assert probe.height == 3

    graph = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")
    cypher = graph.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target", engine="polars").nodes
    assert cypher is not None
    cypher_df = cypher.collect(engine=gpu_engine) if isinstance(cypher, pl.LazyFrame) else cypher
    assert isinstance(cypher_df, pl.DataFrame)
    assert sorted(cypher_df["target"].to_list()) == expected_targets

    chain = graph.gfql([n({"id": "a"}), e_forward(), n()], engine="polars").edges
    assert chain is not None
    chain_df = chain.collect(engine=gpu_engine) if isinstance(chain, pl.LazyFrame) else chain
    assert isinstance(chain_df, pl.DataFrame)
    assert sorted(zip(chain_df["src"].to_list(), chain_df["dst"].to_list())) == expected_edges
