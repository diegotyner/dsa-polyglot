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
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        opt = [0] * n

        if n <= 2:
            return max(nums[0], nums[-1])
        opt[0], opt[1] = nums[0], max(nums[0], nums[1])

        for i in range(2, n):  # starting from third el
            opt[i] = max(opt[i - 1], nums[i] + opt[i - 2])
        print(opt)

        return opt[-1]


@dataclass
class TestCase:
    nums: List[int]
    expected: int


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase([1, 2, 3, 1], 4),
        TestCase([2, 7, 9, 3, 1], 12),
        TestCase([2, 1, 1, 2], 4),
        TestCase([5], 5),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.rob(t.nums)
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
