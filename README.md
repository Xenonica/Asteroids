# Asteroids

Python OOP project from [Boot.dev](https://boot.dev).

## Motivation

This project is a hands-on exercise in object-oriented programming with Python. It applies core OOP concepts — inheritance, polymorphism, encapsulation, and composition — by building a classic arcade game. The goal is to reinforce OOP principles through practical implementation, creating a fun and interactive game while learning how to structure code effectively.

## Quick Start

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
uv run python main.py
```

Or with a standard virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .
python main.py
```

## Usage

Controls:

| Key | Action |
|-----|--------|
| W | Thrust forward |
| S | Thrust backward |
| A | Rotate left |
| D | Rotate right |
| Space | Shoot |

The game spawns asteroids from the screen edges. Shoot them to break them into smaller pieces. Avoid collisions — hitting an asteroid ends the game.

## Contributing

This is a Boot.dev project exercise. Contributions for learning purposes are welcome. Fork the repo, make your changes, and open a pull request. Please keep the scope focused on the core OOP learning objectives.
