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
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
      pass


@dataclass
class TestCase:
    candidates: List[int]
    target: int
    expected: List[List[int]]


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
        TestCase([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        TestCase([2], 1, []),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.combinationSum(t.candidates, t.target)
        # order doesn't matter: sort each combo, then the list of combos
        actual = sorted(sorted(c) for c in (actual or []))
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
