"""pong.paddle — Paddle.

Implement ``Paddle``:

- Holds a pygame ``Rect`` sized with ``PADDLE_WIDTH`` and ``PADDLE_HEIGHT`` from
  ``pong.settings``.
- ``move_up`` / ``move_down`` shift by ``PADDLE_SPEED`` from settings, then clamp.
- ``clamp_to_screen``: keep rect fully inside vertical bounds ``[0, SCREEN_HEIGHT]``.

Hints:

- Import pygame normally at the top of this file once you rely on pygame types.
- Import settings lazily inside methods **or** after settings is implemented—it keeps import
  order predictable while you're still filling in constants.

Suggested API (match if you wire ``Game`` the obvious way):

- ``class Paddle``
- ``__init__(self, x: int, y: int) -> None``
- ``move_up(self) -> None``
- ``move_down(self) -> None``
- ``clamp_to_screen(self) -> None``

Acceptance checklist:

- Two paddles can move independently without leaving the window vertically.
"""


class Paddle:
    def __init__(self, x: int, y: int) -> None:
        raise NotImplementedError("Implement Paddle.__init__: create self.rect pygame.Rect(...)")

    def move_up(self) -> None:
        raise NotImplementedError("Implement Paddle.move_up using PADDLE_SPEED and clamping")

    def move_down(self) -> None:
        raise NotImplementedError("Implement Paddle.move_down using PADDLE_SPEED and clamping")

    def clamp_to_screen(self) -> None:
        raise NotImplementedError("Implement Paddle.clamp_to_screen using SCREEN_HEIGHT")
