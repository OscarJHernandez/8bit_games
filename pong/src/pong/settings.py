"""pong.settings — central constants.

Implement everything listed below as **module-level** names (exact spellings).

Suggested starting values match the repo tech spec:

- ``SCREEN_WIDTH`` — int pixels (640)
- ``SCREEN_HEIGHT`` — int pixels (360)
- ``FPS`` — int target frames per second (60)

Colors are ``(r, g, b)`` tuples of ints:

- ``BACKGROUND_COLOR``
- ``FOREGROUND_COLOR``

Paddle sizing and speed:

- ``PADDLE_WIDTH``, ``PADDLE_HEIGHT``, ``PADDLE_SPEED``

Ball:

- ``BALL_SIZE`` — edge length if you draw a square ball
- ``BALL_SPEED_X``, ``BALL_SPEED_Y`` — starting velocity magnitude (sign can flip in logic)

Positions:

- ``LEFT_PADDLE_X``
- ``RIGHT_PADDLE_X`` — derive from ``SCREEN_WIDTH`` (spec used ``SCREEN_WIDTH - 40``)

Remove this scaffolding when done:

- Implement the constants normally (simple assignments).
- Delete ``_EXPECTED_SETTING_NAMES`` and ``__getattr__`` below—they only exist so you get a
  clear error *before* obscure ``ImportError: cannot import name ...`` cascades elsewhere.

Acceptance checklist (for this file):

- All names paddle/ball/game need are defined here exactly once.
- ``RIGHT_PADDLE_X`` is consistent with paddle width so paddles fit on-screen.
"""

_EXPECTED_SETTING_NAMES = frozenset(
    {
        "SCREEN_WIDTH",
        "SCREEN_HEIGHT",
        "FPS",
        "BACKGROUND_COLOR",
        "FOREGROUND_COLOR",
        "PADDLE_WIDTH",
        "PADDLE_HEIGHT",
        "PADDLE_SPEED",
        "BALL_SIZE",
        "BALL_SPEED_X",
        "BALL_SPEED_Y",
        "LEFT_PADDLE_X",
        "RIGHT_PADDLE_X",
    }
)


def __getattr__(name: str):
    """Raise a helpful error until you replace this module body with plain constants."""
    if name in _EXPECTED_SETTING_NAMES:
        raise NotImplementedError(
            f"pong.settings: define `{name}=...` "
            "(see module docstring for names and suggested values).\n\n"
            "When every constant exists as a normal assignment, delete __getattr__ entirely."
        )
    raise AttributeError(f"setting {name!r}")
