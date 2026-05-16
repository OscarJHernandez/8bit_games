"""pong.ball — Ball.

Implement ``Ball``:

Attributes (typical pattern):

- ``rect`` — ``pygame.Rect`` with width/height from ``BALL_SIZE``
- ``vx``, ``vy`` — horizontal/vertical velocities (ints)

Methods:

- ``__init__`` — create geometry and starting velocities, then ``reset()`` (or equivalent) so you
  do not duplicate start logic twice.
- ``reset`` — center ball on ``(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)`` **and**
  invert ``vx`` **or otherwise** alternate serve direction (spec flipped ``vx`` on every point).
  Think about edge cases before you lock behavior in stone.
- ``update`` — move ``rect`` by ``vx`` / ``vy`` each tick.
- ``bounce_x`` / ``bounce_y`` — flip the corresponding velocity component.

Hints:

- If you collide with paddles elsewhere, callers may snap ``rect`` to the paddle edge to avoid the
  ball getting stuck horizontally.

Acceptance checklist:

- Moves every frame ``update`` runs.
- ``reset`` works after scoring (called from Game).
"""


class Ball:
    def __init__(self) -> None:
        raise NotImplementedError("Implement Ball geometry + velocities + initial reset semantics")

    def reset(self) -> None:
        raise NotImplementedError("Implement Ball.reset: center and serve direction policy")

    def update(self) -> None:
        raise NotImplementedError("Implement Ball.update: translate rect")

    def bounce_x(self) -> None:
        raise NotImplementedError("Implement horizontal velocity reversal")

    def bounce_y(self) -> None:
        raise NotImplementedError("Implement vertical velocity reversal")
