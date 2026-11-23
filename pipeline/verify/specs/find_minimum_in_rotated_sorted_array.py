"""Find Minimum in Rotated Sorted Array: distinct ints, sorted ascending, then rotated."""
METHOD = "findMin"
COMPARE = "exact"


def reference(nums):
    return min(nums)


CASES = [
    ([3, 4, 5, 6, 1, 2],), ([4, 5, 0, 1, 2, 3],), ([4, 5, 6, 7],), ([1],), ([2, 1],), ([1, 2],),
    ([5, 1, 2, 3, 4],), ([2, 3, 4, 5, 1],), ([-1000, 1000],), ([1000, -1000],),
]


def random_case(rng):
    nums = sorted(rng.sample(range(-50, 50), rng.randint(1, 10)))
    k = rng.randrange(len(nums))
    return (nums[k:] + nums[:k],)
