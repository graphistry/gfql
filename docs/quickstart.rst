Quickstart
==========

Run local graph queries on pandas and Polars dataframes. Install ``gfql`` from
PyPI:

.. code-block:: bash

   pip install gfql
   # With Polars support (Python 3.9+):
   pip install "gfql[polars]"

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
