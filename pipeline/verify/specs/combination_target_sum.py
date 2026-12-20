"""Combination Target Sum: distinct nums 2..30, target 2..30; each number may be used any number of times."""
METHOD = "combinationSum"
COMPARE = "groups"


def reference(nums, target):
    result = []

    def go(start, remaining, combo):
        if remaining == 0:
            result.append(list(combo))
            return
        for i in range(start, len(nums)):
            if nums[i] <= remaining:
                combo.append(nums[i])
                go(i, remaining - nums[i], combo)
                combo.pop()

    go(0, target, [])
    return result


CASES = [
    ([2, 5, 6, 9], 9), ([3, 4, 5], 16), ([3], 5), ([2], 2), ([2, 3, 5], 8), ([7, 3, 2], 18), ([30], 30),
    ([2, 3, 6, 7], 7), ([5, 10], 3),
]


def random_case(rng):
    return (rng.sample(range(2, 31), rng.randint(1, 6)), rng.randint(2, 30))
