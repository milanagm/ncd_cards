"""Depth of Binary Tree: 0..100 nodes, values -100..100, tree in level order with None gaps."""
from .lowest_common_ancestor_in_binary_search_tree import bst_level_order

METHOD = "maxDepth"
COMPARE = "tree_in"


def reference(level_order):
    # Level order: count levels by walking the queue level by level.
    if not level_order:
        return 0
    depth, level, i = 0, [level_order[0]], 1
    while level:
        depth += 1
        nxt = []
        for _ in level:
            for _side in range(2):
                if i < len(level_order) and level_order[i] is not None:
                    nxt.append(level_order[i])
                i += 1
        level = nxt
    return depth


CASES = [
    ([1, 2, 3, None, None, 4],), ([],), ([1],), ([1, 2],), ([1, None, 2, None, 3, None, 4],),
    ([1, 2, 3, 4, 5, 6, 7],), ([-100, None, 100],),
]


def random_case(rng):
    return (bst_level_order(rng.sample(range(-100, 101), rng.randint(1, 15))),)
