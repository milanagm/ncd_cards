"""Count Number of Islands: grid of "0"/"1" strings, 1..100 rows and columns (random grids kept small)."""
from ._grid import grid

METHOD = "numIslands"
COMPARE = "exact"


def reference(g):
    g = [row[:] for row in g]
    count = 0
    for r in range(len(g)):
        for c in range(len(g[0])):
            if g[r][c] == "1":
                count += 1
                stack = [(r, c)]
                g[r][c] = "0"
                while stack:
                    y, x = stack.pop()
                    for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                        if 0 <= ny < len(g) and 0 <= nx < len(g[0]) and g[ny][nx] == "1":
                            g[ny][nx] = "0"
                            stack.append((ny, nx))
    return count


CASES = [
    ([["0", "1", "1", "1", "0"], ["0", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]],),
    ([["1", "1", "0", "0", "1"], ["1", "1", "0", "0", "1"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]],),
    ([["0"]],), ([["1"]],), ([["1", "0", "1"]],), ([["1"], ["0"], ["1"]],), ([["1", "0"], ["0", "1"]],),
]


def random_case(rng):
    return (grid(rng, ["0", "1"], [1, 1]),)
