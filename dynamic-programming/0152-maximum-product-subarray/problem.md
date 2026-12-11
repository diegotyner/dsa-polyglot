# 152. Maximum Product Subarray (Medium)

Given an integer array `nums`, find a **contiguous non-empty subarray** that has the
largest product, and return the product.

The answer is guaranteed to fit in a 32-bit integer.

**Example 1:** `nums = [2,3,-2,4]` → `6` (subarray `[2,3]`)

**Example 2:** `nums = [-2,0,-1]` → `0` (`[-2,-1]` is not contiguous)

**Constraints:**
- `1 <= nums.length <= 2 * 10^4`
- `-10 <= nums[i] <= 10`
- The product of any prefix or suffix of `nums` fits in a 32-bit integer.

**Signature:** `int maxProduct(vector<int>& nums)`

**Tip:** do Maximum Subarray (53) first — this is the twist on it.
