.. _`code style and linting`:

Code style and linting
======================


Code style
----------

aoc is formatted with `ruff format <https://docs.astral.sh/ruff/formatter/>`_, a
Black-compatible formatter. All Python files should be formatted with it (this is
checked in :ref:`CI <ci configuration>`).

The easiest way to work with ruff is by using an integration with your editor. See
https://docs.astral.sh/ruff/editors/. You can also run it manually:

.. code-block:: console

    $ uv run ruff format aoc


Linting and import sorting
--------------------------

aoc uses `ruff <https://docs.astral.sh/ruff/linter/>`_ for linting (static code
analysis) and import sorting. Ruff should not report any violations when running it on
the ``aoc`` code base. Again, this is checked in CI.

In some exceptions we can ignore a violation, for example if fixing it would result in
less readable code. This should be avoided as much as possible though.

.. code-block:: console

    $ uv run ruff check --fix aoc


Type checking
-------------
aoc uses type hints which are checked using `ty <https://docs.astral.sh/ty/>`_.
This tool can spot typing bugs and makes for easier code maintenance and debugging.

.. code-block:: console

    $ uv run ty check aoc

Docstring style
---------------
While not enforced, we recommend using `napoleon style docstrings <https://sphinxcontrib-napoleon.readthedocs.io/en/latest/>`_
