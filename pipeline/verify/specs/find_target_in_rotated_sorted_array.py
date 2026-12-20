"""Find Target in Rotated Sorted Array: distinct ints -1000..1000, sorted ascending, then rotated."""
METHOD = "search"
COMPARE = "exact"


def reference(nums, target):
    return nums.index(target) if target in nums else -1


CASES = [
    ([3, 4, 5, 6, 1, 2], 1), ([3, 5, 6, 0, 1, 2], 4), ([1], 1), ([1], 0), ([2, 1], 1), ([1, 3], 3),
    ([5, 1, 3], 5), ([4, 5, 6, 7, 0, 1, 2], 0), ([-1000, 1000], 1000), ([1000, -1000], -1000),
]


def random_case(rng):
    nums = sorted(rng.sample(range(-50, 50), rng.randint(1, 10)))
    k = rng.randrange(len(nums))
    target = rng.choice(nums) if rng.random() < 0.7 else rng.randint(-50, 50)
    return (nums[k:] + nums[:k], target)
