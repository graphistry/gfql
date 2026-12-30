Quickstart
==========

Run local graph queries on pandas, Polars, and cuDF dataframes. Install
``gfql`` from PyPI with ``pip`` or ``uv``:

.. code-block:: bash

   # pip
   pip install gfql
   pip install "gfql[polars]"

   # uv
   uv add gfql
   uv add "gfql[polars]"

Optional algorithm plugins (``graphblas``, ``igraph``, ``networkx``,
``networkit``) are available as extras, for example
``pip install "gfql[graphblas,igraph,networkx,networkit]"``. For CUDA GPUs,
install RAPIDS (``cudf-cu12``, ``cudf-polars-cu12``, ``cugraph-cu12``) from
``https://pypi.nvidia.com``.

To run the example scripts from a local repository checkout instead, install the
checkout with ``python -m pip install -e '.[polars]'``.

Pandas
------

Run the pandas example from the repository root:

.. code-block:: bash

   python examples/quickstart.py

.. literalinclude:: examples/quickstart.py
   :language: python

The query prints nodes whose target ids are ``b`` and ``c``, edges ``a -> b`` and
``a -> c``, and degree nodes with ``a = 2``, ``b = 1``, and ``c = 1``.

Polars
------

Run the Polars example from the repository root:

.. code-block:: bash

   python examples/quickstart_polars.py

.. literalinclude:: examples/quickstart_polars.py
   :language: python

The query results match the pandas example: target ids ``b`` and ``c``, edges
``a -> b`` and ``a -> c``, and degrees ``a = 2``, ``b = 1``, and ``c = 1``.
``Graph.get_degrees()`` currently returns a pandas nodes frame even for Polars
inputs.

Next steps
----------

- `GFQL overview <https://gfql.readthedocs.io/en/latest/gfql/overview.html>`_
- `SQL/Cypher/GFQL translation guide <https://gfql.readthedocs.io/en/latest/gfql/translate.html>`_
- `PyGraphistry GitHub repository <https://github.com/graphistry/pygraphistry>`_
