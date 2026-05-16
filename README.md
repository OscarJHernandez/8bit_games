# 8bit_games

Collection of small games. Shared Python tooling uses one virtualenv at this directory.

## Setup (shared environment)

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e "./pong[dev]"
```

Pinned dependencies for what is installed live in [`requirements.txt`](requirements.txt).

## Games

- [Pong](pong/README.md) — run `pong` once the editable install finishes.
