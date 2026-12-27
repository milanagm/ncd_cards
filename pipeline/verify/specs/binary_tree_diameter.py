"""Binary Tree Diameter: 1..100 nodes, values -100..100, level order with None gaps; edges on the longest path."""
from ._tree import build, height
from .lowest_common_ancestor_in_binary_search_tree import bst_level_order

METHOD = "diameterOfBinaryTree"
COMPARE = "tree_in"


def reference(level_order):
    def best(node):
        if node is None:
            return 0
        return max(height(node[1]) + height(node[2]), best(node[1]), best(node[2]))
    return best(build(level_order))


CASES = [
    ([1, None, 2, 3, 4, 5],), ([1, 2, 3],), ([1],), ([1, 2],), ([1, 2, 3, 4, 5],),
    ([1, 2, None, 3, 4, 5, None, None, 6],),
]


def random_case(rng):
    return (bst_level_order(rng.sample(range(-100, 101), rng.randint(1, 15))),)
