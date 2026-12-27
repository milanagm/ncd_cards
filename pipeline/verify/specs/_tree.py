"""Level-order trees as nested lists [val, left, right] for the tree specs' references."""


def build(level_order):
    if not level_order:
        return None
    nodes = [None if v is None else [v, None, None] for v in level_order]
    queue, i = [nodes[0]], 1
    for node in queue:
        for side in (1, 2):
            if i < len(nodes) and nodes[i] is not None:
                node[side] = nodes[i]
                queue.append(nodes[i])
            i += 1
    return nodes[0]


def height(node):
    return 0 if node is None else 1 + max(height(node[1]), height(node[2]))
