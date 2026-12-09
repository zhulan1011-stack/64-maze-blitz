[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhulan1011-stack/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhulan1011-stack/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# Two-Way Maze Runner — 64-Maze Blitz

A Python 3.13 solver for make.fun's 64-Maze Blitz: each test holds a batch of
mazes (at most 250,000 cells in total, each maze at most 120×120) and asks for
the shortest S→E path length of every maze, or -1 when E is unreachable.
Entries that pass every hidden test are ranked by CPU time.

Why this design: the grid is embedded in a padded frame of '#' cells, so the
breadth-first search needs no bounds or newline checks in its inner loop —
every neighbour is a single byte comparison. Small mazes run a plain
level-by-level BFS with early exit; large ones run a **bidirectional BFS**
from S and E at once, expanding the smaller frontier, which cuts the explored
area sharply on open mazes.

Implementation notes:

- Whole-file parse on raw bytes; S and E located with `bytes.find`.
- The padded frame makes left/right moves land on '#' at row edges, so no
  per-step coordinate arithmetic or edge guards are needed.
- Input/output directories resolve through `MAKEFUN_INPUT_DIR` /
  `MAKEFUN_OUTPUT_DIR` when set, falling back to `/input` and `/output`.
- Standard library only; deterministic — repeated runs write identical bytes.

Verification: the kit's own local grader (real harness, Python 3.13) scores
the public examples 3/3 for 100/100 points; a 460-maze random fuzz matches an
independent reference solver exactly; worst synthetic case at the hidden
tests' maximum size runs in about 0.07 s against the 0.75 s per-test cap.
