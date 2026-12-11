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
    def subarraySum(self, nums: List[int], k: int) -> int:
      pass


@dataclass
class TestCase:
    nums: List[int]
    k: int
    expected: int


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase([1, 1, 1], 2, 2),
        TestCase([1, 2, 3], 3, 2),
        TestCase([1, -1, 0], 0, 3),
        TestCase([3, 4, 7, 2, -3, 1, 4, 2], 7, 4),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.subarraySum(t.nums, t.k)
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
