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
    def coinChange(self, coins: List[int], amount: int) -> int:
        # n = len(coins)
        #
        # def take_helper(idx, amt_left):
        #     if amt_left < 0 or idx >= n:
        #         return float("inf")
        #     if amt_left == 0:
        #         return 0
        #
        #     best_take = take_helper(idx, amt_left - coins[idx]) + 1
        #     best_skip = take_helper(idx + 1, amt_left)
        #
        #     return min(best_take, best_skip)
        #
        # best = take_helper(0, amount)
        # return int(best) if best != float("inf") else -1

        # now that we have the recursive solution, lets formalize it in DP.
        # the above is a bottom up recursion. how do we split into a top down? or can i just do a bottom up DP? is that a thing?
        # our recurrence is min(take+1, skip)

        n = len(coins)
        dp = [[float("inf")] * n for _ in range(amount + 1)]

        for j in range(n):  # its free to return 0 amt
            dp[0][j] = 0

        # fill out the basic recurrence, only able to buy the 1st coin
        for i in range(amount + 1):
            buy_idx = i - coins[0]
            if buy_idx < 0:
                continue
            coins_used = dp[buy_idx][0]
            if coins_used != float("inf"):
                dp[i][0] = coins_used + 1

        # fill out relation
        for i in range(1, amount + 1):
            for j in range(1, n):
                skip = dp[i][j - 1]
                buy = float("inf")
                buy_idx = i - coins[j]
                if buy_idx >= 0:
                    buy = dp[buy_idx][j]
                dp[i][j] = min(skip, buy + 1)

        # print(dp)
        best = dp[-1][-1]
        print(dp[-1])
        return int(best) if best != float("inf") else -1


@dataclass
class TestCase:
    coins: List[int]
    amount: int
    expected: int


if __name__ == "__main__":
    s = Solution()

    tests = [
        TestCase([1, 2, 5], 11, 3),
        TestCase([2], 3, -1),
        TestCase([10000000, 1, 5], 100000, 20000),
        TestCase([1], 0, 0),
        TestCase([186, 419, 83, 408], 6249, 20),
    ]

    correct = 0
    for i, t in enumerate(tests):
        actual = s.coinChange(t.coins, t.amount)
        passed = actual == t.expected
        correct += passed

        print(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        print(f"\tExpected: {t.expected}")
        print(f"\tActual:   {actual}")

    print(f"\n{correct} / {len(tests)} correct.")
