"""Invert a Binary Tree: 0..100 nodes, values -100..100, tree in level order with None gaps."""
from .lowest_common_ancestor_in_binary_search_tree import bst_level_order

METHOD = "invertTree"
COMPARE = "tree"


def reference(level_order):
    # Mirror the tree: rebuild it as nested tuples, swap children, serialize again.
    if not level_order:
        return []
    nodes = [None if v is None else [v, None, None] for v in level_order]
    queue, i = [nodes[0]], 1
    for node in queue:
        for side in (1, 2):
            if i < len(nodes) and nodes[i] is not None:
                node[side] = nodes[i]
                queue.append(nodes[i])
            i += 1
    out, queue = [], [nodes[0]]
    for node in queue:
        if node is None:
            out.append(None)
        else:
            out.append(node[0])
            queue += [node[2], node[1]]
    while out[-1] is None:
        out.pop()
    return out


CASES = [
    ([1, 2, 3, 4, 5, 6, 7],), ([3, 2, 1],), ([],), ([1],), ([1, 2],), ([1, None, 2],),
    ([1, 2, None, 3, None, 4],), ([-100, 100, 0, None, 5],),
]


def random_case(rng):
    values = rng.sample(range(-100, 101), rng.randint(1, 15))
    return (bst_level_order(values),)
