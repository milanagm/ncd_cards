"""Balanced Binary Tree: 0..1000 nodes, values -1000..1000 (random trees kept small), level order with None gaps."""
from ._tree import build, height
from .lowest_common_ancestor_in_binary_search_tree import bst_level_order

METHOD = "isBalanced"
COMPARE = "tree_in"


def reference(level_order):
    def ok(node):
        return node is None or (abs(height(node[1]) - height(node[2])) <= 1 and ok(node[1]) and ok(node[2]))
    return ok(build(level_order))


CASES = [
    ([1, 2, 3, None, None, 4],), ([1, 2, 3, None, None, 4, None, 5],), ([],), ([1],), ([1, 2],),
    ([1, None, 2, None, 3],), ([1, 2, 3, 4, None, None, 5, 6, None, None, 7],), ([1, 2, 2, 3, 3, None, None, 4, 4],),
]


def random_case(rng):
    return (bst_level_order(rng.sample(range(-1000, 1001), rng.randint(1, 12))),)
