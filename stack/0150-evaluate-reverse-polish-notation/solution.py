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
    def evalRPN(self, tokens: List[str]) -> int:
      pass


@dataclass
class TestCase:
    tokens: List[str]
    expected: int


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase(["2", "1", "+", "3", "*"], 9),
        TestCase(["4", "13", "5", "/", "+"], 6),
        TestCase(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], 22),
        TestCase(["3", "-4", "/"], 0),
        TestCase(["42"], 42),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.evalRPN(t.tokens)
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
