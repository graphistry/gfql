"""Private bridge to the pinned PyGraphistry Plottable implementation."""
from __future__ import annotations

from typing import Any


def require_native_graph(value: object) -> Any:
    """Return a PyGraphistry graph or fail closed."""
    if not (
        callable(getattr(value, "gfql", None))
        and callable(getattr(value, "get_degrees", None))
        and hasattr(value, "_nodes")
        and hasattr(value, "_edges")
    ):
        raise TypeError("expected a PyGraphistry Plottable")
    return value


def new_native_graph(
    nodes: Any,
    edges: Any,
    node: str,
    source: str,
    destination: str,
) -> Any:
    """Build one isolated native graph without touching global auth state."""
    from graphistry import GraphistryClient

    graph = GraphistryClient().edges(edges, source, destination).nodes(nodes, node)
    return require_native_graph(graph)


def nodes_frame(graph: Any) -> Any:
    """Borrow the native nodes frame."""
    return graph._nodes


def edges_frame(graph: Any) -> Any:
    """Borrow the native edges frame."""
    return graph._edges


def run_gfql(graph: Any, query: Any, options: dict[str, Any]) -> Any:
    """Run local GFQL and return the native result graph."""
    return require_native_graph(graph.gfql(query, **options))


def run_get_degrees(graph: Any, col: str, degree_in: str, degree_out: str) -> Any:
    """Run native degree computation and return the native result graph."""
    result = graph.get_degrees(col=col, degree_in=degree_in, degree_out=degree_out)
    return require_native_graph(result)
