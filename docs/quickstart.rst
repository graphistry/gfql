Quickstart
==========

Run local graph queries on pandas, Polars, and cuDF dataframes.

Choose an install flow
----------------------

Pick the flow that matches your environment and hardware.

- **0. Externally managed environment.**
  Use this inside a container, conda environment, or locked system image that
  already provides a matching ``graphistry`` build and your dataframe stack:

  .. code-block:: bash

     pip install --no-deps gfql

- **1. pandas on CPU.**
  The core package installs ``graphistry``, ``pandas``, ``pyarrow``, and
  ``numpy``:

  .. code-block:: bash

     pip install gfql
     # or with uv:
     uv add gfql

- **2. Polars on CPU.**
  Adds Polars for eager ``DataFrame`` and lazy ``LazyFrame`` queries:

  .. code-block:: bash

     pip install "gfql[polars]"
     # or with uv:
     uv add "gfql[polars]"

- **3. cuDF on NVIDIA GPU.**
  Runs ``cudf.DataFrame`` queries on CUDA GPUs. Install RAPIDS ``cudf`` for
  your CUDA version from the `NVIDIA RAPIDS install guide <https://docs.rapids.ai/install/>`_
  or start from a RAPIDS container. For CUDA 12 with ``pip``:

  .. code-block:: bash

     pip install --extra-index-url=https://pypi.nvidia.com gfql cudf-cu12

- **4. Polars GPU.**
  Runs Polars plans on NVIDIA GPUs through ``cudf_polars``. This flow needs
  ``gfql[polars]`` together with the RAPIDS GPU stack: ``cudf`` and
  ``cudf-polars``. For CUDA 12 with ``pip``:

  .. code-block:: bash

     pip install --extra-index-url=https://pypi.nvidia.com \
       "gfql[polars]" cudf-cu12 cudf-polars-cu12

  On CUDA 13 systems, replace ``-cu12`` with ``-cu13`` per the NVIDIA RAPIDS
  install guide.

- **5. Local repository checkout.**
  Install a local clone of ``graphistry/gfql`` in editable mode to run the
  bundled example scripts directly:

  .. code-block:: bash

     python -m pip install -e ".[polars]"

Optional algorithm plugins
--------------------------

Install algorithm plugins separately from your dataframe backend to run
``CALL graphistry.<backend>.*`` procedures inside Cypher queries.

CPU extras forwarded by ``gfql``:

- ``graphblas``: sparse linear algebra graph algorithms via ``graphistry.graphblas.*``.
- ``igraph``: community detection, centrality, and shortest paths via ``graphistry.igraph.*``.
- ``networkx``: Python graph algorithms via ``graphistry.nx.*``.
- ``networkit``: multi-threaded graph analytics via ``graphistry.networkit.*``.

Install one extra or all four:

.. code-block:: bash

   pip install "gfql[graphblas,igraph,networkx,networkit]"
   # or with uv:
   uv add "gfql[graphblas,igraph,networkx,networkit]"

For GPU graph algorithms via ``CALL graphistry.cugraph.*``, add RAPIDS
``cugraph`` alongside ``cudf``:

.. code-block:: bash

   pip install --extra-index-url=https://pypi.nvidia.com cugraph-cu12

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
``Graph`` also accepts ``polars.LazyFrame`` inputs.
``Graph.get_degrees()`` currently returns a pandas nodes frame even for Polars
inputs.

cuDF
----

Bind ``cudf.DataFrame`` tables and pass ``engine="cudf"``:

.. code-block:: python

   import cudf
   from gfql import Graph

   nodes = cudf.DataFrame({"id": ["a", "b", "c"]})
   edges = cudf.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]})
   g = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")

   print(g.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target", engine="cudf").nodes)

Polars GPU
----------

Bind eager or lazy Polars frames and pass ``engine="polars-gpu"`` to execute
plans on the GPU through ``cudf_polars``:

.. code-block:: python

   import polars as pl
   from gfql import Graph

   nodes = pl.DataFrame({"id": ["a", "b", "c"]}).lazy()
   edges = pl.DataFrame({"src": ["a", "a"], "dst": ["b", "c"]}).lazy()
   g = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")

   print(g.gfql("MATCH (a)-[r]->(b) RETURN b.id AS target", engine="polars-gpu").nodes)

Algorithm plugins
-----------------

Run a Cypher ``CALL`` procedure after installing the matching plugin extra:

.. code-block:: python

   import pandas as pd
   from gfql import Graph

   nodes = pd.DataFrame({"id": ["a", "b", "c"]})
   edges = pd.DataFrame({"src": ["a", "b", "c"], "dst": ["b", "c", "a"]})
   g = Graph(nodes=nodes, edges=edges, node="id", source="src", destination="dst")

   scores = g.gfql(
       "CALL graphistry.igraph.pagerank() YIELD nodeId, pagerank RETURN nodeId, pagerank"
   )
   print(scores.nodes)

Next steps
----------

- `GFQL overview <https://docs.gfql.org/en/latest/gfql/overview.html>`_
- `Choosing an engine <https://docs.gfql.org/en/latest/gfql/engines.html>`_
- `SQL/Cypher/GFQL translation guide <https://docs.gfql.org/en/latest/gfql/translate.html>`_
- `PyGraphistry GitHub repository <https://github.com/graphistry/pygraphistry>`_

If GFQL helps your work, star both `graphistry/gfql <https://github.com/graphistry/gfql>`_
and `graphistry/pygraphistry <https://github.com/graphistry/pygraphistry>`_, where much of
the GFQL core engine and active development live today.
