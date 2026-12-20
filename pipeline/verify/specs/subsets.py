"""Subsets: 1..10 distinct ints -10..10, every subset exactly once, order irrelevant."""
METHOD = "subsets"
COMPARE = "groups"


def reference(nums):
    result = [[]]
    for n in nums:
        result += [s + [n] for s in result]
    return result


CASES = [([1, 2, 3],), ([7],), ([0],), ([-10, 10],), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],)]


def random_case(rng):
    return (rng.sample(range(-10, 11), rng.randint(1, 6)),)
