Quickstart
==========

Run local queries on pandas and Polars. From a checkout of this repository,
install the package before running the examples:

.. code-block:: bash

   python -m pip install .
   # Or with Polars support:
   python -m pip install '.[polars]'

Pandas
------

Run the Pandas example from the repository root:

.. code-block:: bash

   python examples/quickstart.py

.. literalinclude:: examples/quickstart.py
   :language: python

The query prints nodes whose target ids are ``b`` and ``c``, edges ``a -> b`` and ``a -> c``,
and degree nodes with ``a = 2``, ``b = 1``, and ``c = 1``.

Polars
------

Run the Polars example from the repository root:

.. code-block:: bash

   python examples/quickstart_polars.py

.. literalinclude:: examples/quickstart_polars.py
   :language: python

The query results match the Pandas example: target ids ``b`` and ``c``, edges ``a -> b`` and
``a -> c``, and degrees ``a = 2``, ``b = 1``, and ``c = 1``. On pinned PyGraphistry 0.63.2,
``Graph.get_degrees()`` returns a pandas nodes frame even for Polars inputs.

Next steps
----------

- `GFQL overview <https://pygraphistry.readthedocs.io/en/latest/gfql/overview.html>`_
- `SQL/Cypher/GFQL translation guide <https://pygraphistry.readthedocs.io/en/latest/gfql/translate.html>`_
- `PyGraphistry GitHub repository <https://github.com/graphistry/pygraphistry>`_
