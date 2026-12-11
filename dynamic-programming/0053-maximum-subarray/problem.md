# 53. Maximum Subarray (Medium)

Given an integer array `nums`, find the **contiguous subarray** (containing at least
one number) with the largest sum, and return that sum.

**Example 1:** `nums = [-2,1,-3,4,-1,2,1,-5,4]` → `6` (subarray `[4,-1,2,1]`)

**Example 2:** `nums = [1]` → `1`

**Example 3:** `nums = [5,4,-1,7,8]` → `23`

**Constraints:**
- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

**Signature:** `int maxSubArray(vector<int>& nums)`

**Follow-up:** once you have the O(n) solution, try the divide-and-conquer approach.
