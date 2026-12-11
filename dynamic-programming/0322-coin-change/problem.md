# 322. Coin Change (Medium)

You are given an integer array `coins` of coin denominations and an integer `amount`.

Return the **fewest number of coins** needed to make up exactly `amount`. If that
amount cannot be made up by any combination of the coins, return `-1`.

You have an infinite supply of each kind of coin.

**Example 1:** `coins = [1,2,5], amount = 11` → `3` (5 + 5 + 1)

**Example 2:** `coins = [2], amount = 3` → `-1`

**Example 3:** `coins = [1], amount = 0` → `0`

**Constraints:**
- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 2^31 - 1`
- `0 <= amount <= 10^4`

**Signature:** `int coinChange(vector<int>& coins, int amount)`

**Note:** greedy (always take the biggest coin) does NOT work in general — see test 3.
