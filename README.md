[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Masque999/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Masque999/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

# Fastest Python 3.13 Maze Shortest-Path Solver

Reads every maze in the single `/input/<id>.in` file (mazes separated by one
empty line) and writes one shortest-path length per maze to
`/output/<id>.out`, or `-1` when the exit cannot be reached.

The solver is a bidirectional breadth-first search over a padded byte grid:
the smaller frontier expands one level at a time, walls and visited cells
share one bytearray, and the newline at each row end acts as a wall so moves
never wrap. When a frontier grows wide quickly — open grids, lattices and
lightly walled mazes — it switches to expanding whole frontiers at once as
Python integers used as bit sets, with a level budget that falls back to the
plain search if the maze turns out to wind more than expected. Narrow
corridors and perfect mazes stay on the cell-by-cell search, where they are
fastest.

Pure Python 3.13 standard library, deterministic output.
