"""Lowest Common Ancestor in Binary Search Tree: 2..100 unique values -100..100 in level order, p != q both in
the tree; the returned node is compared by value."""
METHOD = "lowestCommonAncestor"
COMPARE = "tree_node"


def reference(level_order, p, q):
    # In a BST the LCA is the first node on the root path that lies between p and q.
    children = {}
    for v in level_order[1:]:
        if v is not None:
            node = level_order[0]
            while True:
                side = "left" if v < node else "right"
                if (node, side) not in children:
                    children[node, side] = v
                    break
                node = children[node, side]
    node = level_order[0]
    while True:
        if p < node and q < node:
            node = children[node, "left"]
        elif p > node and q > node:
            node = children[node, "right"]
        else:
            return node


def bst_level_order(values):
    """Insert values in this order into a BST, return its level order with None gaps (trailing ones cut)."""
    root = {"val": values[0], "left": None, "right": None}
    for v in values[1:]:
        node = root
        while True:
            side = "left" if v < node["val"] else "right"
            if node[side] is None:
                node[side] = {"val": v, "left": None, "right": None}
                break
            node = node[side]
    out, queue = [], [root]
    for node in queue:
        if node is None:
            out.append(None)
        else:
            out.append(node["val"])
            queue += [node["left"], node["right"]]
    while out[-1] is None:
        out.pop()
    return out


CASES = [
    ([5, 3, 8, 1, 4, 7, 9, None, 2], 3, 8), ([5, 3, 8, 1, 4, 7, 9, None, 2], 3, 4),
    ([5, 3, 8, 1, 4, 7, 9, None, 2], 1, 2), ([2, 1], 1, 2), ([2, None, 3], 3, 2),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5), ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 0, 9),
]


def random_case(rng):
    values = rng.sample(range(-100, 101), rng.randint(2, 15))
    p, q = rng.sample(values, 2)
    return (bst_level_order(values), p, q)
