# 198. House Robber (Medium)

You are a robber planning to rob houses along a street. Each house has some amount
of money stashed, given as `nums[i]`. The only constraint stopping you from robbing
all of them is that adjacent houses have connected security systems: **if two
adjacent houses are robbed on the same night, the police are alerted.**

Return the maximum amount of money you can rob tonight without alerting the police.

**Example 1:** `nums = [1,2,3,1]` → `4` (rob house 0 and house 2: 1 + 3)

**Example 2:** `nums = [2,7,9,3,1]` → `12` (rob houses 0, 2, 4: 2 + 9 + 1)

**Constraints:**
- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 400`

**Signature:** `int rob(vector<int>& nums)`

**Hint (only if stuck):** what's the best you can do considering only the first `i` houses?
