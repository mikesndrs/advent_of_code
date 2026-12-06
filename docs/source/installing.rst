.. _`installing`:

Installing aoc
=================================

Ubuntu installation
-------------------

* Install system packages

  .. code-block:: bash

    sudo apt update
    sudo apt install build-essential git-all curl

* Setup a project folder and clone git repository

  .. code-block:: bash

    mkdir projects
    cd projects
    git clone git@github.com:mikesndrs/advent_of_code.git
    cd advent_of_code

* Install `uv <https://docs.astral.sh/uv/>`_ and the python dependencies

  .. code-block:: bash

    curl -LsSf https://astral.sh/uv/install.sh | sh
    # Creates .venv and installs aoc (editable) with the test and lint groups
    uv sync

* Test the installation

  .. code-block:: bash

    uv run python -c "import aoc; print(aoc.__version__)"
    uv run pytest

* To build the aoc documentation, execute:

  .. code-block:: bash

    uv run --group docs make -C docs html
