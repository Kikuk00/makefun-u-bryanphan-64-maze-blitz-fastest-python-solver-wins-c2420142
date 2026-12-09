"""Fastest Python solver for 64-Maze Blitz.

Reads a batch of mazes and writes, per maze, the minimum 4-directional
step count from 'S' to 'E' (or -1 if unreachable).

Grading I/O: reads /input/<id>.in (the only file in /input) and writes
/output/<id>.out.  Standard input / output are used only as a fallback
(so the listing's sample check works too).

Speed: a bidirectional breadth-first search per maze over a flat grid
padded with walls.  The padded border removes every bounds check from
the hot loop; cells are plain ints in lists/bytearrays, no (row, col)
tuples, dicts or sets anywhere near the search.  The grid bytearray
marks walls (0), open cells (1), cells reached from 'S' (2) and cells
reached from 'E' (3); a single signed int list holds both sides'
distances (positive from 'S', negative from 'E'), so a meeting of the
two frontiers yields the exact shortest length.  Each step expands the
shallower side's frontier, which keeps the first meeting optimal and
ends unreachable searches as soon as one side's pocket is exhausted.
"""

import os
import sys

# bytes translation: '#' -> 0 (wall), '.' -> 1 (open), 'S' -> 2, 'E' -> 3.
# The start/exit cells are marked directly while the grid is built, so no
# per-row search for them is needed afterwards.
_TR = bytes({35: 0, 46: 1, 83: 2, 69: 3}.get(i, 1) for i in range(256))


def solve_maze(rows, r, c):
    """Shortest S->E steps in one maze, or -1.  rows: list of bytes."""
    w = c + 2  # padded width
    n = (r + 2) * w
    grid = bytearray(n)
    base = w
    for row in rows:
        grid[base:base + c] = row.translate(_TR)
        base += w
    start = grid.index(2)
    goal = grid.index(3)

    dist = [0] * n
    grid[start] = 2
    dist[start] = 1
    grid[goal] = 3
    dist[goal] = -1
    fs = [start]
    fe = [goal]
    ds = 0
    de = 0
    while fs and fe:
        if ds <= de:
            ds += 1
            nxt = []
            append = nxt.append
            nd = ds + 1
            for u in fs:
                v = u - 1
                g = grid[v]
                if g == 1:
                    grid[v] = 2
                    dist[v] = nd
                    append(v)
                elif g == 3:
                    return ds - dist[v] - 1
                v = u + 1
                g = grid[v]
                if g == 1:
                    grid[v] = 2
                    dist[v] = nd
                    append(v)
                elif g == 3:
                    return ds - dist[v] - 1
                v = u - w
                g = grid[v]
                if g == 1:
                    grid[v] = 2
                    dist[v] = nd
                    append(v)
                elif g == 3:
                    return ds - dist[v] - 1
                v = u + w
                g = grid[v]
                if g == 1:
                    grid[v] = 2
                    dist[v] = nd
                    append(v)
                elif g == 3:
                    return ds - dist[v] - 1
            fs = nxt
        else:
            de += 1
            nxt = []
            append = nxt.append
            nd = -(de + 1)
            for u in fe:
                v = u - 1
                g = grid[v]
                if g == 1:
                    grid[v] = 3
                    dist[v] = nd
                    append(v)
                elif g == 2:
                    return de + dist[v] - 1
                v = u + 1
                g = grid[v]
                if g == 1:
                    grid[v] = 3
                    dist[v] = nd
                    append(v)
                elif g == 2:
                    return de + dist[v] - 1
                v = u - w
                g = grid[v]
                if g == 1:
                    grid[v] = 3
                    dist[v] = nd
                    append(v)
                elif g == 2:
                    return de + dist[v] - 1
                v = u + w
                g = grid[v]
                if g == 1:
                    grid[v] = 3
                    dist[v] = nd
                    append(v)
                elif g == 2:
                    return de + dist[v] - 1
            fe = nxt
    return -1


def solve(data):
    """data: whole input as bytes -> answers as one string."""
    toks = data.split()
    t = int(toks[0])
    out = []
    p = 1
    for _ in range(t):
        r = int(toks[p])
        c = int(toks[p + 1])
        p += 2
        rows = toks[p:p + r]
        p += r
        out.append(str(solve_maze(rows, r, c)))
    return '\n'.join(out) + '\n'


def main():
    in_dir = '/input'
    out_dir = '/output'
    if os.path.isdir(in_dir):
        names = os.listdir(in_dir)
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), 'rb') as f:
                data = f.read()
            result = solve(data)
            os.makedirs(out_dir, exist_ok=True)
            stem = name[:-3] if name.endswith('.in') else name
            with open(os.path.join(out_dir, stem + '.out'), 'wb') as f:
                f.write(result.encode())
            return
    data = sys.stdin.buffer.read()
    sys.stdout.write(solve(data))


if __name__ == '__main__':
    main()
