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
    def maxSubArray(self, nums: List[int]) -> int:
        # Kadanes algorithm:
        # - in effect, just making a good decision at each element whether to:
        #   1) extend subarray. do with positive numbers and when it doesnt make sense to start a new subarray (no benefit to restarting, hold out for better)
        #   2) start new subarray. do when cur subarray is negative and just the current element makes it greater
        # - globally track max seen and cur subarray
        arr_max = nums[0]
        cur_arr = nums[0]

        for num in nums[1:]:
            if cur_arr < 0 and num > cur_arr:
                cur_arr = num
            else:
                cur_arr += num
            arr_max = max(arr_max, cur_arr)
        return arr_max


@dataclass
class TestCase:
    nums: List[int]
    expected: int


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        TestCase([1], 1),
        TestCase([5, 4, -1, 7, 8], 23),
        TestCase([-3, -1, -2], -1),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.maxSubArray(t.nums)
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
