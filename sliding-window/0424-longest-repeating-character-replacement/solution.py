from typing import List, Optional, Tuple, Dict, Set
from collections import defaultdict, deque, Counter, OrderedDict
from dataclasses import dataclass
import heapq
import bisect
import functools
import itertools
import math
import sys


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
      pass


@dataclass
class TestCase:
    s: str
    k: int
    expected: int


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase("ABAB", 2, 4),
        TestCase("AABABBA", 1, 4),
        TestCase("AAAA", 0, 4),
        TestCase("ABCDE", 1, 2),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.characterReplacement(t.s, t.k)
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
