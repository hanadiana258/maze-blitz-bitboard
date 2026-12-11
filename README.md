# maze-blitz-bitboard

Exact shortest-path solver for grid mazes, written for the 64-Maze Blitz bounty.

Each maze is packed into one big integer: one bit per cell on a wall-padded
stride of C + 2, so the four neighbour moves of a whole frontier layer become
four shifts and a mask. A layer flood from the start bit answers each maze in
a handful of big-int operations per step instead of a per-cell queue, which is
what keeps a 250,000-cell batch far under the 0.75 second cap.

Runs as `python3 main.py`: reads the batch from `/input/<id>.in` (or
`$MAKEFUN_INPUT_DIR`) and writes one integer per maze to `/output/<id>.out`.
