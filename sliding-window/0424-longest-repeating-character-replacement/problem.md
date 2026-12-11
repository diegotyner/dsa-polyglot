# 424. Longest Repeating Character Replacement (Medium)

You are given a string `s` and an integer `k`. You can choose any character of the
string and change it to any other uppercase English character. You can perform this
operation at most `k` times.

Return the length of the **longest substring containing the same letter** you can get
after performing the above operations.

**Example 1:** `s = "ABAB", k = 2` → `4` (replace both A's with B's, or vice versa)

**Example 2:** `s = "AABABBA", k = 1` → `4` (replace the middle 'A' → "AABBBBA", "BBBB")

**Constraints:**
- `1 <= s.length <= 10^5`
- `s` consists of only uppercase English letters.
- `0 <= k <= s.length`

**Signature:** `int characterReplacement(string s, int k)`
