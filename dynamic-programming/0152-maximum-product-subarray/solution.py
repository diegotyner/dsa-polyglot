from re import sub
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
    def maxProduct(self, nums: List[int]) -> int:
        # off the top of my head, a few rules of thumb;
        # 1) on 0, subarray must end? test subarr to 0 and stash to 0, continue
        # 2) otherwise, we test extending. we need to track a pos subarr and a "stashed" neg subarr
        #   1) on positive, grow or reset if subarr is none
        #   2) on neg:
        # if no stash: put in stash if nothing, and set subarr to none. we have nothing to grow here.
        # if stash: pop and set stash to none

        max_arr = nums[0]
        sub_arr = nums[0]
        # need to store a stash if first el
        stash = None if sub_arr >= 0 else sub_arr

        for num in nums[1:]:
            print(max_arr, sub_arr, stash)
            if num == 0:
                stash, sub_arr = None, 0
            elif num > 0:
                # if its an edge case (0 or neg)
                if sub_arr <= 0:
                    sub_arr = num
                else:  # the simple case of extend
                    sub_arr *= num
            else:  # if neg
                if not stash:
                    sub_arr *= num
                    stash = sub_arr
                else:  # if stash
                    popped = num * stash
                    stash = None
                    sub_arr *= popped

            max_arr = max(max_arr, sub_arr)
        return max_arr


@dataclass
class TestCase:
    nums: List[int]
    expected: int


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase([2, 3, -2, 4], 6),
        TestCase([-2, 0, -1], 0),
        TestCase([-2, 3, -4], 24),
        TestCase([-2, -2, -2, -2], 16),
        TestCase([-2], -2),
        TestCase([0, 2], 2),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.maxProduct(t.nums)
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
