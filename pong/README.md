# Pong

A minimal Pong-style game using Python and [pygame-ce](https://github.com/pycommunitygames/pygame-ce).

## What you’ll learn

- Open a window, caption it, match a steady frame rate with `Clock`, and shut down cleanly (`pygame.quit()`).
- Read held keys continuously with `pygame.key.get_pressed` (versus one-shot key events).
- Move `pygame.Rect` objects (`x`/`y`) and clamp them inside the playspace (`SCREEN_HEIGHT`).
- Simple velocity modeling (`vx` / `vy`) and bouncing (flip horizontal or vertical speed).
- Basic collision overlap checks (`colliderect`, wall bounds).
- Lightweight game rules: tally scores, reset the ball between points.

## Requirements

- Python 3.12+

## Setup

Use the **repository root** virtual environment (shared with other games). From the parent directory (`8bit_games/`, which contains `pong/`):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e "./pong[dev]"
```

Pinned packages for this workspace are tracked in **`requirements.txt` at the repository root**.

See also pygame-ce tutorials and API reference once you reach the loop ([introduction](https://pygame.readthedocs.io/en/latest/tutorials/en/introduction.html), [index](https://pygame.readthedocs.io/en/latest/genindex.html)); you do not need to read everything upfront.

## Run

After you implement [`src/pong/main.py`](src/pong/main.py) and [`src/pong/game.py`](src/pong/game.py):

```bash
pong
```

Alternatively:

```bash
python -m pong.main
```

## Formatting

From repo root:

```bash
ruff format pong
ruff check pong
```

---

## Learning path

**Philosophy:** start with simple behavior you can visually confirm, pause when confused, skim the spoiler hints later in this README only if blocked. Detailed API contracts stay in **module docstrings**—read each file alongside the step below.

### Why this order matters

Everything else imports numbers from **`settings`** first (`SCREEN_WIDTH`, speeds, …). **`Paddle`** and **`Ball`** are small reusable objects; **`Game`** wires pygame, input, collisions, scoring, drawing; **`main`** only boots the loop. Dependencies flow: constants → moving pieces → director → launcher.

### Milestones (implement in sequence)

Each step assumes previous ones unless noted. Peek at **[module docstrings](src/pong/)** for exact names and checklists.

1. **`[settings.py](src/pong/settings.py)`** — One place for sizes, speeds, positions, FPS, colors.  
   **Goal:** typed-out constants everywhere the game needs them.

   **Checkpoint:** With the editable install activated, importing values works (numbers/tuples):

   ```bash
   python -c "from pong import settings as s; print(s.SCREEN_WIDTH, s.FPS)"
   ```

   When every name exists as normal assignments at module level: delete **`_EXPECTED_SETTING_NAMES`** and **`__getattr__`** (they only steer you toward missing constants).

2. **`[paddle.py](src/pong/paddle.py)`** — A paddle is a **`Rect`** with `move_up` / `move_down` clamped vertically.

   **Checkpoint:** Tiny smoke test—no traceback when creating and clamping paddles:

   ```bash
   python -c "import pygame; pygame.init(); from pong.paddle import Paddle; pygame.quit(); print('ok')"
   ```

   (You may tighten that snippet once your `__init__` works.)

3. **`[ball.py](src/pong/ball.py)`** — Velocity, `reset` after scores, bounce helpers.

   **Checkpoint:** Instantiate, call `reset`, then `update` a few times in a scratch REPL—you should see the rect move.

4. **`[game.py](src/pong/game.py)`** — Event loop + drawing + collisions + scoring.

   **Checkpoint:** **`pong`** opens a stable window with visible paddles and ball, movement, bouncing, invisible score counters acceptable until fonts.

5. **`[main.py](src/pong/main.py)`** — Construct **`Game`** and call **`run()`**; **`if __name__ == "__main__"`**.

   **Checkpoint:** **`pong`** and **`python -m pong.main`** behave the same; exit does not freeze the IDE.

### Optional stretch goals

These are intentional “phase 2” items after the loop feels solid:

- Render scores using `pygame.font` (`game.py` already mentions deferring fonts).
- Tweak pacing (paddle speed curves, randomized serve angle)—only after correctness.

### Big picture: one frame

Roughly speaking, each frame should:

1. React to **`QUIT`** (and any toggles you add later).
2. Read keyboard state → move paddles → keep them inside the lane.
3. Advance the simulation (move the ball this tick).
4. Resolve overlaps/out-of-bounds (walls → paddles → scoring + ball reset).

   **Concept:** collisions are usually judged **after** the ball moves. If you test collisions *before* `ball.update()`, you react to **last frame’s position**, which tends to lag by one visual step and hides bugs—or creates them—depending on timings.

5. Clear and draw rectangles, then **`pygame.display.flip()`**.
6. **`clock.tick(FPS)`** so the loop does not peg one CPU core at ludicrous speed.

```mermaid
flowchart LR
  events["EventsQuit"]
  input["ReadKeysClampPaddles"]
  simulate["MoveBall"]
  resolve["WallsThenPaddlesThenScoreReset"]
  present["ClearDrawFlip"]
  tick["ClockTickFPS"]
  events --> input --> simulate --> resolve --> present --> tick
```

### Hints (spoilers)

Expand only when you want a tighter default—you can diverge deliberately once basics work.

<details>
<summary>Paddle vertical start</summary>

Center vertically with integer math:

`(SCREEN_HEIGHT - PADDLE_HEIGHT) // 2`

(or “half screen minus half paddle height”—same formula).

You must have **`SCREEN_HEIGHT`** and **`PADDLE_HEIGHT`** implemented in **`settings`** first.

</details>

<details>
<summary>Ball <code>reset</code></summary>

Serve from the pixel center **`(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)`**. A simple alternating serve is to **flip horizontal speed** **`vx`** on every point scored so play does not bias one side indefinitely.

Keep **`BALL_SPEED_X` / `BALL_SPEED_Y`** magnitudes in **`settings`**; handle sign in **`reset`** logic.

</details>

<details>
<summary>Recommended call order inside <code>update</code> (mental model)</summary>

Think: **paddle motion already applied**, then **`ball.update()`**, then **wall collisions**, then **paddle collisions** (possibly nudging the ball out so it does not re-trigger every frame), then **scoring** if the ball sailed past boundaries. Rendering stays in **`draw`**, outside **`update`** so state changes stay grouped logically.

Exactly how you split helpers is up to you; names in **`game.py`** are suggestions aligned with pygame tutorials.

</details>

### When you’re stuck

| Symptom | Things to sanity-check |
|--------|-------------------------|
| Window is black / flashes | Forgot **`flip()`**, draw every frame **after** clear, foreground color contrasts background. |
| Paddles leave the arena | Clamp using **`SCREEN_HEIGHT`** and **`PADDLE_HEIGHT`**, typically `clamp_to_screen()` after moves. |
| Ball tunnels through paddles | Test overlap **after** movement; widen logical checks if speed is extreme; reposition ball outside paddle thickness on bounce. |
| Ball vibrates stuck on a paddle | “Depenetrate”: after **`colliderect`**, slide **`rect`** to paddle’s outer edge so next frame overlap is false unless player moves into it intentionally. |
| Ball never reflects off ceilings | Forgot **`bounce_y`** on top/bottom; compare **`rect.top`** / **`rect.bottom`** to **0** and **`SCREEN_HEIGHT`**. |
| Scores never change | Off-screen tests (**`ball.rect`** vs **0 / SCREEN_WIDTH**) or forgot **`Ball.reset`** after incrementing counters. |
| CPU fan screams | Forgot **`tick(FPS)`** or called it twice oddly; single clock per **`Game`** instance. |

Re-read **`Rect`** and **`colliderect`** in pygame’s docs—they are the primitives this exercise practices.

---

## Done?

You can call the exercise finished when:

- Window opens cleanly; quit closes promptly (no **`pygame`** hang **after shutdown** quirks).
- Paddles and ball render with distinct rectangles.
- **W/S** moves left paddle; **Up/Down** moves right paddle; neither escapes vertically.
- Ball bounces off top/bottom; bounces believably off paddles (no chatter).
- Passing left/right boundaries increments the correct invisible counter and resets the ball smoothly.
- (Optional) Fonts show scores—you can postpone until the loop feels correct.
