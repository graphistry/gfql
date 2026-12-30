"""Private bridge to the pinned PyGraphistry Plottable implementation."""
from __future__ import annotations

from typing import TYPE_CHECKING, Optional, Protocol, runtime_checkable

if TYPE_CHECKING:
    from graphistry.compute.gfql.query_types import GFQLQuery
    from graphistry.Plottable import Plottable as NativeGraph

    from .graph import Frame


@runtime_checkable
class _GraphSurface(Protocol):
    _nodes: Optional[Frame]
    _edges: Optional[Frame]

    def gfql(self, query: GFQLQuery, **options: object) -> NativeGraph: ...  # hygiene-ok: engine kwargs

    def get_degrees(self, col: str, degree_in: str, degree_out: str) -> NativeGraph: ...


def require_native_graph(value: NativeGraph) -> NativeGraph:
    """Return a PyGraphistry graph or fail closed."""
    if not isinstance(value, _GraphSurface) or not callable(value.gfql) or not callable(value.get_degrees):
        raise TypeError("expected a PyGraphistry Plottable")
    return value


def new_native_graph(
    nodes: Frame,
    edges: Frame,
    node: str,
    source: str,
    destination: str,
) -> NativeGraph:
    """Build one isolated native graph without touching global auth state."""
    from graphistry import GraphistryClient

    graph = GraphistryClient().edges(edges, source, destination).nodes(nodes, node)
    return require_native_graph(graph)


def nodes_frame(graph: NativeGraph) -> Optional[Frame]:
    """Borrow the native nodes frame."""
    return graph._nodes


def edges_frame(graph: NativeGraph) -> Optional[Frame]:
    """Borrow the native edges frame."""
    return graph._edges


def run_gfql(graph: NativeGraph, query: GFQLQuery, options: dict[str, object]) -> NativeGraph:
    """Run local GFQL and return the native result graph."""
    return require_native_graph(graph.gfql(query, **options))


def run_get_degrees(graph: NativeGraph, col: str, degree_in: str, degree_out: str) -> NativeGraph:
    """Run native degree computation and return the native result graph."""
    result = graph.get_degrees(col=col, degree_in=degree_in, degree_out=degree_out)
    return require_native_graph(result)
