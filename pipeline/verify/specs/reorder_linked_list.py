"""Reorder Linked List: 1..1000 nodes, values 1..1000; reordered in place, the list from the original head is
compared."""
METHOD = "reorderList"
COMPARE = "inplace_list"


def reference(values):
    out, l, r = [], 0, len(values) - 1
    while l <= r:
        out.append(values[l])
        if l != r:
            out.append(values[r])
        l, r = l + 1, r - 1
    return out


CASES = [([2, 4, 6, 8],), ([2, 4, 6, 8, 10],), ([1],), ([1, 2],), ([1, 2, 3],), ([7, 7, 7, 7, 7, 7],)]


def random_case(rng):
    return ([rng.randint(1, 1000) for _ in range(rng.randint(1, 12))],)
