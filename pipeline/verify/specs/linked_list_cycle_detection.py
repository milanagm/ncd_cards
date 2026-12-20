"""Linked List Cycle Detection: values may repeat, pos is the index the tail points back to (-1: none).
0..1000 nodes, values -1000..1000."""
METHOD = "hasCycle"
COMPARE = "cycle"


def reference(values, pos):
    return pos >= 0


CASES = [
    ([1, 2, 3, 4], 1), ([1, 2], -1), ([1], -1), ([1], 0), ([1, 1], -1), ([1, 2, 1], -1), ([5, 5, 5], 2),
    ([3, 2, 0, -4], 1), ([-1000, 1000], 0), ([], -1),
]


def random_case(rng):
    values = [rng.randint(-3, 3) for _ in range(rng.randint(1, 8))]
    pos = rng.randrange(len(values)) if rng.random() < 0.5 else -1
    return (values, pos)
