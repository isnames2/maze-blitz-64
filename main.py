"""64-Maze Blitz: fastest Python shortest-path solver.

Reads a batch of mazes from /input/<id>.in (or MAKEFUN_INPUT_DIR) and writes
one shortest-path length per maze to /output/<id>.out (or MAKEFUN_OUTPUT_DIR).

Design for speed (the 0.75 s cap includes Python start-up):
- The grid is flattened to one bytes object, padded with a one-cell wall
  border, so neighbour look-ups need no bounds checks.
- Walls are pre-marked as visited (bytes.translate, C speed), so each
  neighbour costs a single `if not visited[v]` test.
- Layer-by-layer BFS over flat integer indices: no distance array, no
  (row, column) pairs, no dicts or sets.
"""

import os

HASH = 35  # ord('#')
# translate table: '#' -> 1, every other byte -> 0 (walls pre-marked visited)
_WALL_TABLE = bytes(1 if i == HASH else 0 for i in range(256))


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = os.listdir(in_dir)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        lines = f.read().split(b"\n")

    pos = 0
    total = int(lines[pos])
    pos += 1
    out = []
    for _ in range(total):
        r, c = lines[pos].split()
        rows = int(r)
        cols = int(c)
        pos += 1
        w = cols + 2
        # Flat grid padded with '#' on every side.
        grid = b"#" * w + b"".join(
            b"#" + lines[pos + i] + b"#" for i in range(rows)
        ) + b"#" * w
        pos += rows
        start = grid.find(b"S")
        end = grid.find(b"E")
        visited = bytearray(grid.translate(_WALL_TABLE))
        visited[start] = 1
        frontier = [start]
        level = 0
        ans = -1
        # Check for the exit when a cell is taken off the frontier (one test
        # per cell) instead of when each neighbour is found (up to four
        # tests per cell): the exit sits in the frontier at its own level,
        # so the answer is the same.
        while frontier:
            nxt = []
            append = nxt.append
            done = False
            for u in frontier:
                if u == end:
                    ans = level
                    done = True
                    break
                v = u - 1
                if not visited[v]:
                    visited[v] = 1
                    append(v)
                v = u + 1
                if not visited[v]:
                    visited[v] = 1
                    append(v)
                v = u - w
                if not visited[v]:
                    visited[v] = 1
                    append(v)
                v = u + w
                if not visited[v]:
                    visited[v] = 1
                    append(v)
            if done or not nxt:
                break
            frontier = nxt
            level += 1
        out.append(str(ans))
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write("\n".join(out).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
