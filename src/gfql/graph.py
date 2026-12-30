"""Thin standalone Graph wrapper around one PyGraphistry graph."""
from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional, Union

import pandas as pd
from graphistry.Engine import is_polars_df
from graphistry.utils.lazy_import import lazy_cudf_import

from . import _native

if TYPE_CHECKING:
    import cudf
    import polars as pl
    from graphistry.compute.gfql.query_types import GFQLQuery
    from graphistry.Plottable import Plottable as NativeGraph
    from typing_extensions import TypeGuard

    Frame = Union[pd.DataFrame, pl.DataFrame, pl.LazyFrame, cudf.DataFrame]
else:
    Frame = Any
    NativeGraph = Any
    GFQLQuery = Any


def _is_frame(value: object) -> TypeGuard[Frame]:
    if isinstance(value, pd.DataFrame):
        return True
    if is_polars_df(value):
        import polars as pl

        return isinstance(value, (pl.DataFrame, pl.LazyFrame))
    has_cudf, _, cudf_mod = lazy_cudf_import()
    if has_cudf and cudf_mod is not None:
        return bool(isinstance(value, cudf_mod.DataFrame))
    return False


def _require_frame(frame: Frame, name: str) -> None:
    if not _is_frame(frame):
        raise TypeError(f"{name} must be a pandas, Polars, or cuDF dataframe")


def _require_binding(value: str, name: str) -> None:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{name} binding must be a non-empty string")


class Graph:
    """Thin wrapper around a single PyGraphistry graph."""

    __slots__ = ("_native",)

    def __init__(
        self,
        nodes: Frame,
        edges: Frame,
        node: str,
        source: str,
        destination: str,
    ) -> None:
        _require_frame(nodes, "nodes")
        _require_frame(edges, "edges")
        _require_binding(node, "node")
        _require_binding(source, "source")
        _require_binding(destination, "destination")
        self._native = _native.new_native_graph(nodes, edges, node, source, destination)

    @classmethod
    def from_graphistry(cls, graph: NativeGraph) -> Graph:
        """Wrap an existing PyGraphistry graph without copying it."""
        wrapped = cls.__new__(cls)
        wrapped._native = _native.require_native_graph(graph)
        return wrapped

    def to_graphistry(self) -> NativeGraph:
        """Return the wrapped PyGraphistry graph itself."""
        return self._native

    @property
    def nodes(self) -> Optional[Frame]:
        """Return the borrowed nodes frame."""
        return _native.nodes_frame(self._native)

    @property
    def edges(self) -> Optional[Frame]:
        """Return the borrowed edges frame."""
        return _native.edges_frame(self._native)

    def gfql(self, query: GFQLQuery, **options: object) -> Graph:  # hygiene-ok: pass through engine kwargs
        """Run a local GFQL query and wrap the resulting graph."""
        return Graph.from_graphistry(_native.run_gfql(self._native, query, options))

    def get_degrees(
        self,
        col: str = "degree",
        degree_in: str = "degree_in",
        degree_out: str = "degree_out",
    ) -> Graph:
        """Return a new graph whose nodes include degree columns.

        Backend follows PyGraphistry's get_degrees() resolution; on pinned
        PyGraphistry 0.63.3 a Polars graph yields a pandas nodes frame.
        """
        result = _native.run_get_degrees(self._native, col, degree_in, degree_out)
        return Graph.from_graphistry(result)
