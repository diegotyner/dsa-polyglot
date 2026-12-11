# 560. Subarray Sum Equals K (Medium)

Given an array of integers `nums` and an integer `k`, return the **total number of
subarrays** whose sum equals `k`.

A subarray is a contiguous non-empty sequence of elements within the array.

**Example 1:** `nums = [1,1,1], k = 2` → `2`

**Example 2:** `nums = [1,2,3], k = 3` → `2` (`[1,2]` and `[3]`)

**Constraints:**
- `1 <= nums.length <= 2 * 10^4`
- `-1000 <= nums[i] <= 1000`
- `-10^7 <= k <= 10^7`

**Signature:** `int subarraySum(vector<int>& nums, int k)`

**Note:** values can be negative, so a sliding window does NOT work here. The brute
force O(n^2) is fine as a first pass; aim for O(n).
