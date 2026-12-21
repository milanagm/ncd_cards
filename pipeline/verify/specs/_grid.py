"""Random grids for the graph specs, kept small so recursive solutions stay below Python's recursion limit."""


def grid(rng, cells, weights, max_side=8):
    rows, cols = rng.randint(1, max_side), rng.randint(1, max_side)
    return [rng.choices(cells, weights, k=cols) for _ in range(rows)]
