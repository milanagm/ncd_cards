"""Islands and Treasure: -1 water, 0 treasure, 2147483647 land; every land cell gets its distance to the nearest
treasure in place (unreachable stays 2147483647). 1..100 rows and columns (random grids kept small)."""
from ._grid import grid

METHOD = "islandsAndTreasure"
COMPARE = "inplace"
INF = 2147483647


def reference(g):
    g = [row[:] for row in g]
    frontier = [(r, c) for r in range(len(g)) for c in range(len(g[0])) if g[r][c] == 0]
    while frontier:
        nxt = []
        for y, x in frontier:
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < len(g) and 0 <= nx < len(g[0]) and g[ny][nx] == INF:
                    g[ny][nx] = g[y][x] + 1
                    nxt.append((ny, nx))
        frontier = nxt
    return g


CASES = [
    ([[INF, -1, 0, INF], [INF, INF, INF, -1], [INF, -1, INF, -1], [0, -1, INF, INF]],),
    ([[0, -1], [INF, INF]],), ([[0]],), ([[INF]],), ([[-1]],), ([[INF, -1, 0]],), ([[0, INF, INF, 0]],),
]


def random_case(rng):
    return (grid(rng, [-1, 0, INF], [1, 1, 4]),)
