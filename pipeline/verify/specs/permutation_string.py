"""Permutation in String: does s2 contain a substring that is a permutation of s1?"""
from ._gen import text

METHOD = "checkInclusion"
COMPARE = "exact"


def reference(s1, s2):
    n = len(s1)
    return any(sorted(s2[i:i + n]) == sorted(s1) for i in range(len(s2) - n + 1))


CASES = [
    ("abc", "lecabee"), ("abc", "lecaabee"), ("ab", "eidbaooo"), ("ab", "eidboaoo"), ("a", "a"), ("a", "b"),
    ("abc", "ab"), ("aab", "aba"), ("adc", "dcda"), ("hello", "ooolleoooleh"), ("ab", "ba"),
]


def random_case(rng):
    return (text(rng, "abc", 1, 4), text(rng, "abc", 1, 10))
