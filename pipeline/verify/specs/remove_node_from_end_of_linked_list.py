"""Remove Node From End of Linked List: 1..30 nodes, values 0..100, 1 <= n <= length."""
METHOD = "removeNthFromEnd"
COMPARE = "linked_list"


def reference(values, n):
    return values[:len(values) - n] + values[len(values) - n + 1:]


CASES = [
    ([1, 2, 3, 4], 2), ([5], 1), ([1, 2], 2), ([1, 2], 1), ([1, 2, 3], 3), ([1, 2, 3], 1), ([7, 7, 7], 2),
    ([0, 100], 1),
]


def random_case(rng):
    values = [rng.randint(0, 100) for _ in range(rng.randint(1, 30))]
    return (values, rng.randint(1, len(values)))
