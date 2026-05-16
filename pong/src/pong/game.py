"""pong.game — ``Game``: window, loop, collisions, scoring, rendering.

Architectural rule (stay boring):

- Game orchestrates pygame + objects; Paddle/Ball encode their own mechanics.

Implement ``Game`` lifecycle:

Initialization (``__init__``):

- ``pygame.init()``
- ``pygame.display.set_mode`` using ``SCREEN_WIDTH``, ``SCREEN_HEIGHT``
- Caption string e.g. ``"Pong"``
- ``pygame.time.Clock``
- Two ``Paddle`` instances horizontally at ``LEFT_PADDLE_X`` / ``RIGHT_PADDLE_X`` and vertically
  centered (hint: halfway down screen minus half paddle height—or match your earlier spec sketch).
- One ``Ball`` instance
- ``left_score`` / ``right_score`` counters initialized to ``0``
- Loop flag ``self.running``

Main loop (``run``):

- Repeat while ``self.running`` handles:

  #. Events (QUIT sets ``running = False``)
  #. Input (see keyboard map below)
  #. Logic update (movement + collisions + scoring + resets)
  #. Rendering (clear, draw rects, flip)
  #. Tick clock toward ``FPS`` from settings

- After exiting loop call ``pygame.quit()`` so the OS window closes cleanly.

Input map (baseline spec):

- Left paddle: ``W`` up, ``S`` down
- Right paddle: Up / Down arrows
- Prefer ``pygame.key.get_pressed`` for continuous movement.

Gameplay rules:

- Walls: top/bottom — reverse vertical velocity when overlapping vertical bounds.

- Paddle collision:

  Use ``colliderect`` or equivalent; after bounce, reposition outside paddle so overlapping next
  frame does not endlessly flip velocities (spec nudged rect to outer edge).

Scoring rules:

- If ball exits **left**: right player scores (+1 ``right_score`` maybe), reset ball.
- If ball exits **right**: left player scores, reset ball.
- Decide exact exit tests with care (spec compared ``ball.rect.right < 0`` / ``ball.rect.left > SCREEN_WIDTH``).

Drawing:

- Fill background ``BACKGROUND_COLOR``
- Draw ``FOREGROUND_COLOR`` rects for paddles + ball via ``pygame.draw.rect``

Optional later milestone (explicitly defer now if you wish):

- Draw scores with fonts after core loop works.

Suggested method breakdown (recommended names—you can rename if you refactor consistently):

- ``handle_events`` — ``QUIT`` handling
- ``handle_input`` — keyboard polling drives paddles
- ``update`` — calls helpers below
- ``handle_wall_collision`` — top/bottom bounds
- ``handle_paddle_collision`` — bounce + depenetrate
- ``handle_scoring`` — tally + reset
- ``draw`` — frame presentation

Learning note — ``run`` versus ``update``:

- ``run``: owns the pygame *session*: keep ``self.running`` true until ``QUIT``, call the small helpers
  below in a loop each frame (events → input → ``update`` → ``draw`` → ``Clock.tick(FPS)``), then exit
  with ``pygame.quit()`` exactly once paths exit.
- ``update``: reconciles *simulation rules* each tick after input already moved paddles: ball translates,
  overlaps with ceilings/floor return believable velocities, overlaps with paddles likewise (often with
  a tiny reposition so rects do not chatter), balls past the sidelines score opponents and delegate to
  ``Ball.reset()`` (or equivalent).

Usual pygame pattern: advance positions first, resolve collisions afterward, paint last. That mirrors
physical intuition for this sprint—after ``ball.update()`` you test the **new** frame’s overlap so
reactions belong to visible motion instead of reacting one frame late.

Acceptance checklist from spec:

Window opens cleanly; paddles visible; ball visible; both players move; paddles bounded;
ball reflects off top/bottom; ball reflects off paddles; score increments invisible counter is okay
until you add font rendering; resets after scoring; quitting closes window without hang.
"""


class Game:
    def __init__(self) -> None:
        raise NotImplementedError("Implement Game.__init__: pygame surfaces, paddles, ball, clock")

    def run(self) -> None:
        raise NotImplementedError("Implement Game.run: lifecycle loop ending with pygame.quit()")

    def handle_events(self) -> None:
        raise NotImplementedError("Implement QUIT closes self.running safely")

    def handle_input(self) -> None:
        raise NotImplementedError("Implement WASD + arrow-driven paddle moves")

    def update(self) -> None:
        raise NotImplementedError("Implement update ordering: ball physics + collisions + scoring")

    def handle_wall_collision(self) -> None:
        raise NotImplementedError("Implement bounce off SCREEN_HEIGHT ceilings/floors")

    def handle_paddle_collision(self) -> None:
        raise NotImplementedError("Implement collisions with Paddle rects")

    def handle_scoring(self) -> None:
        raise NotImplementedError("Implement out-of bounds scoring + Ball.reset pairing")

    def draw(self) -> None:
        raise NotImplementedError("Implement clears + rects + pygame.display.flip()")
