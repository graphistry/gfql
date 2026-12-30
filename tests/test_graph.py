"""Integration tests for the standalone Graph wrapper."""
from __future__ import annotations

import socket
import warnings
from typing import Any, cast

import graphistry.compute
import pandas as pd
import pytest
import requests
from graphistry.compute.exceptions import GFQLSyntaxError

import gfql
from gfql import Chain, Graph, e, e_forward, e_reverse, e_undirected, n

BACKENDS = ["pandas", "polars", "polars_lazy"]


def _frames(backend: str) -> tuple[Any, Any]:
    if backend == "pandas":
        nodes = pd.DataFrame({"id": ["a", "b", "c"]})
        edges = pd.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
        return nodes, edges
    pl: Any = pytest.importorskip("polars")
    nodes = pl.DataFrame({"id": ["a", "b", "c"]})
    edges = pl.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
    if backend == "polars_lazy":
        return nodes.lazy(), edges.lazy()
    return nodes, edges


def _graph(backend: str) -> Graph:
    nodes, edges = _frames(backend)
    return Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")


def _run(graph: Graph, query: Any, backend: str, **options: Any) -> Graph:
    if backend in ("polars", "polars_lazy"):
        options.setdefault("engine", "polars")
    return graph.gfql(query, **options)


def _materialize(frame: Any) -> Any:
    if type(frame).__name__ == "LazyFrame":
        return frame.collect()
    return frame


def _assert_backend(frame: Any, backend: str) -> None:
    if backend == "pandas":
        assert isinstance(frame, pd.DataFrame)
    else:
        pl: Any = pytest.importorskip("polars")
        assert isinstance(frame, (pl.DataFrame, pl.LazyFrame))


@pytest.mark.parametrize("backend", BACKENDS)
def test_quickstart_contract(backend: str) -> None:
    graph = _graph(backend)

    targets = _run(
        graph,
        "MATCH (a)-[r]->(b) RETURN b.id AS target",
        backend,
    ).nodes
    assert targets is not None
    _assert_backend(targets, backend)
    targets_df = _materialize(targets)
    assert list(targets_df.columns) == ["target"]
    assert sorted(targets_df["target"].to_list()) == ["b", "c"]

    chain = _run(graph, [n({"id": "a"}), e_forward(), n()], backend)
    assert chain.edges is not None
    _assert_backend(chain.edges, backend)
    edges_df = _materialize(chain.edges)
    assert len(edges_df) == 2
    assert set(edges_df.columns) == {"src", "dst"}
    assert sorted(zip(edges_df["src"].to_list(), edges_df["dst"].to_list())) == [
        ("a", "b"),
        ("a", "c"),
    ]

    degrees = graph.get_degrees().nodes
    direct_degrees = Graph.from_graphistry(graph.to_graphistry().get_degrees()).nodes
    assert degrees is not None
    assert direct_degrees is not None
    assert type(degrees) is type(direct_degrees)
    if backend == "pandas":
        assert isinstance(degrees, pd.DataFrame)
    assert {"id", "degree", "degree_in", "degree_out"} <= set(degrees.columns)
    degree_by_id = dict(zip(degrees["id"].to_list(), degrees["degree"].to_list()))
    assert degree_by_id == {"a": 2, "b": 1, "c": 1}


@pytest.mark.parametrize("backend", BACKENDS)
def test_chain_object_is_accepted(backend: str) -> None:
    graph = _graph(backend)
    chain = Chain([n({"id": "a"}), e_forward(), n()])
    result = _run(graph, chain, backend)
    assert result.edges is not None
    assert len(_materialize(result.edges)) == 2


@pytest.mark.parametrize("backend", BACKENDS)
def test_get_degrees_custom_columns(backend: str) -> None:
    graph = _graph(backend)
    kwargs = {"col": "total", "degree_in": "incoming", "degree_out": "outgoing"}
    degrees = graph.get_degrees(**kwargs).nodes
    direct = Graph.from_graphistry(graph.to_graphistry().get_degrees(**kwargs)).nodes
    assert degrees is not None
    assert direct is not None
    assert type(degrees) is type(direct)
    assert {"id", "total", "incoming", "outgoing"} <= set(degrees.columns)
    totals = dict(zip(degrees["id"].to_list(), degrees["total"].to_list()))
    assert totals == {"a": 2, "b": 1, "c": 1}


@pytest.mark.parametrize("backend", BACKENDS)
def test_empty_results(backend: str) -> None:
    graph = _graph(backend)
    result = _run(
        graph,
        "MATCH (a) WHERE a.id = 'missing' RETURN a.id AS id",
        backend,
    )
    assert result.nodes is not None
    _assert_backend(result.nodes, backend)
    nodes_df = _materialize(result.nodes)
    assert len(nodes_df) == 0
    assert list(nodes_df.columns) == ["id"]


@pytest.mark.parametrize("backend", BACKENDS)
def test_null_properties(backend: str) -> None:
    if backend == "pandas":
        nodes: Any = pd.DataFrame({"id": ["a", "b"], "label": ["A", None]})
        edges: Any = pd.DataFrame({"src": ["a"], "dst": ["b"]})
    else:
        pl: Any = pytest.importorskip("polars")
        nodes = pl.DataFrame({"id": ["a", "b"], "label": ["A", None]})
        edges = pl.DataFrame({"src": ["a"], "dst": ["b"]})
        if backend == "polars_lazy":
            nodes, edges = nodes.lazy(), edges.lazy()
    graph = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")
    result = _run(graph, "MATCH (a) RETURN a.id AS id, a.label AS label", backend)
    assert result.nodes is not None
    nodes_df = _materialize(result.nodes)
    assert set(nodes_df.columns) == {"id", "label"}
    labels = dict(zip(nodes_df["id"].to_list(), nodes_df["label"].to_list()))
    assert labels["a"] == "A"
    assert pd.isna(labels["b"])


@pytest.mark.parametrize("backend", BACKENDS)
def test_parameter_binding(backend: str) -> None:
    graph = _graph(backend)
    query = "MATCH (a)-[r]->(b) WHERE a.id IN $ids RETURN b.id AS target"
    matched = _run(graph, query, backend, params={"ids": ["a"]})
    assert matched.nodes is not None
    assert sorted(_materialize(matched.nodes)["target"].to_list()) == ["b", "c"]
    unmatched = _run(graph, query, backend, params={"ids": ["b"]})
    assert unmatched.nodes is not None
    assert len(_materialize(unmatched.nodes)) == 0


@pytest.mark.parametrize("backend", BACKENDS)
def test_query_errors_propagate(backend: str) -> None:
    graph = _graph(backend)
    with pytest.raises(GFQLSyntaxError) as error:
        _run(graph, "MATCH (a RETURN a", backend)
    assert error.value.code == "invalid-cypher-syntax"
    assert "Invalid Cypher query syntax" in str(error.value)
    with pytest.raises(TypeError):
        _run(graph, [n()], backend, unknown_option=True)


def test_ast_identity() -> None:
    assert gfql.n is graphistry.compute.n
    assert gfql.e is graphistry.compute.e
    assert gfql.e_forward is graphistry.compute.e_forward
    assert gfql.e_reverse is graphistry.compute.e_reverse
    assert gfql.e_undirected is graphistry.compute.e_undirected
    assert gfql.Chain is graphistry.compute.Chain
    assert e is graphistry.compute.e
    assert e_reverse is graphistry.compute.e_reverse
    assert e_undirected is graphistry.compute.e_undirected


@pytest.mark.parametrize("backend", BACKENDS)
def test_native_round_trip(backend: str) -> None:
    graph = _graph(backend)
    native = graph.to_graphistry()
    wrapped = Graph.from_graphistry(native)
    assert wrapped.to_graphistry() is native
    assert wrapped.nodes is graph.nodes
    assert wrapped.edges is graph.edges

    query = [n({"id": "a"}), e_forward(), n()]
    direct = Graph.from_graphistry(native.gfql(query))
    via_wrapper = wrapped.gfql(query)
    assert via_wrapper.to_graphistry() is not native
    assert direct.nodes is not None
    assert direct.edges is not None
    assert via_wrapper.nodes is not None
    assert via_wrapper.edges is not None
    _assert_backend(via_wrapper.nodes, backend)
    _assert_backend(via_wrapper.edges, backend)
    assert _materialize(via_wrapper.nodes).equals(_materialize(direct.nodes))
    assert _materialize(via_wrapper.edges).equals(_materialize(direct.edges))


def test_lazyframe_preserves_lazy_inputs_without_schema_warning() -> None:
    pl: Any = pytest.importorskip("polars")
    nodes = pl.DataFrame({"id": ["a", "b", "c"]}).lazy()
    edges = pl.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]}).lazy()

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        graph = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")

    assert graph.nodes is nodes
    assert graph.edges is edges
    assert isinstance(graph.nodes, pl.LazyFrame)
    assert isinstance(graph.edges, pl.LazyFrame)
    assert not caught


def test_from_graphistry_rejects_other_objects() -> None:
    with pytest.raises(TypeError, match="PyGraphistry"):
        Graph.from_graphistry(cast(Any, object()))


def test_rejects_non_callable_graph_methods() -> None:
    class InvalidGraph:
        _nodes = _edges = None
        gfql = get_degrees = "not callable"

    with pytest.raises(TypeError, match="PyGraphistry"):
        Graph.from_graphistry(cast(Any, InvalidGraph()))


def test_rejects_duck_typed_non_plottable_graph() -> None:
    class ImpostorGraph:
        _nodes = None
        _edges = None

        def gfql(self, query: Any, **options: Any) -> Any:
            return self

        def get_degrees(self, col: str = "degree", degree_in: str = "degree_in", degree_out: str = "degree_out") -> Any:
            return self

    with pytest.raises(TypeError, match="PyGraphistry"):
        Graph.from_graphistry(cast(Any, ImpostorGraph()))


def test_constructor_validation() -> None:
    nodes, edges = _frames("pandas")
    with pytest.raises(ValueError, match="node"):
        Graph(nodes=nodes, edges=edges, node="", source="src", destination="dst")
    with pytest.raises(ValueError, match="source"):
        Graph(nodes=nodes, edges=edges, node="id", source="", destination="dst")
    with pytest.raises(TypeError, match="edges"):
        Graph(nodes=nodes, edges=cast(Any, []), node="id", source="src", destination="dst")

    class FakeFrameWithColumns:
        columns = ["id"]

    with pytest.raises(TypeError, match="nodes"):
        Graph(nodes=cast(Any, FakeFrameWithColumns()), edges=edges, node="id", source="src", destination="dst")
    with pytest.raises(TypeError, match="edges"):
        Graph(nodes=nodes, edges=cast(Any, FakeFrameWithColumns()), node="id", source="src", destination="dst")


def test_constructor_rejects_polars_series() -> None:
    pl: Any = pytest.importorskip("polars")
    nodes, edges = _frames("polars")
    with pytest.raises(TypeError, match="nodes"):
        Graph(nodes=cast(Any, pl.Series("id", ["a"])), edges=edges, node="id", source="src", destination="dst")


@pytest.mark.parametrize("backend", BACKENDS)
def test_does_not_mutate_inputs(backend: str) -> None:
    nodes, edges = _frames(backend)
    nodes_before, edges_before = _frames(backend)
    graph = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")
    assert graph.nodes is nodes
    assert graph.edges is edges
    _run(graph, "MATCH (a)-[r]->(b) RETURN b.id AS target", backend)
    _run(graph, [n({"id": "a"}), e_forward(), n()], backend)
    graph.get_degrees()
    assert _materialize(nodes).equals(_materialize(nodes_before))
    assert _materialize(edges).equals(_materialize(edges_before))


@pytest.mark.parametrize("backend", BACKENDS)
def test_no_network_access(monkeypatch: pytest.MonkeyPatch, backend: str) -> None:
    def fail(*args: Any, **kwargs: Any) -> Any:
        raise AssertionError("network access attempted")

    monkeypatch.setattr(socket, "create_connection", fail)
    monkeypatch.setattr(socket.socket, "connect", fail)
    monkeypatch.setattr(requests.Session, "request", fail)

    graph = _graph(backend)
    _run(graph, "MATCH (a)-[r]->(b) RETURN b.id AS target", backend)
    _run(graph, [n({"id": "a"}), e_forward(), n()], backend)
    graph.get_degrees()
