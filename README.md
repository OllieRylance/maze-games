# maze-games

Three small programs that move an arrow around a maze, made to practise 2D lists.

**Status:** finished with. All three work. I wrote them around 2021.

## What it does

| File | What it is |
|---|---|
| `Maze.py` | An exam question about a robot in a grid, written out in Python. Prints the grid before and after |
| `MapGame.py` | A small maze you play in the terminal |
| `PygameMaze.py` | A bigger maze you play in its own window |

![A red and black maze with a blue arrow in the top left](screenshot.png)

The up arrow key moves forwards. Left and right turn you on the spot.

## How it's built

Python. Each maze is a list of rows, where `1` is a wall and `0` is a path. The player is a direction and a position. `PygameMaze.py` draws with `pygame`, and `MapGame.py` reads the keys with `pynput`.

## How to run it

```
pip install pygame pynput
python PygameMaze.py
python MapGame.py
python Maze.py
```

## Notes to self

- There's no finish line, so nothing happens when you get out.
- Walking out through a gap in the edge can crash `PygameMaze.py`, because there's no map past it.
- `MapGame.py` picks up the arrow keys even when you're in another window. Press Ctrl+C to stop it.
- The window is 1100 pixels tall, which is too big for some screens.
- Turning right is just turning left three times.
