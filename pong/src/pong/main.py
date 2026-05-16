"""pong.main — launcher.

Implement ``main`` such that installing the editable package exposes the ``pong`` console script via
pyproject.toml (``project.scripts`` entry pointing here).

Suggested shape:

#. Import ``Game`` from ``pong.game``
#. Instantiate once
#. Call ``run()`` so pygame tears down cleanly

Also keep the idiomatic::

    if __name__ == "__main__":
        main()

Acceptance checklist:

Running ``python -m pong.main`` or invoking the ``pong`` script starts your loop and exits cleanly.
"""


def main() -> None:
    raise NotImplementedError(
        "Wire up Game instantiation + run()\nSee module docstring and pyproject.toml [project.scripts]"
    )


if __name__ == "__main__":
    main()
