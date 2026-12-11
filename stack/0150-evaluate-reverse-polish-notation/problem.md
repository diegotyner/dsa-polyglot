# 150. Evaluate Reverse Polish Notation (Medium)

You are given an array of strings `tokens` representing an arithmetic expression in
Reverse Polish Notation (postfix). Evaluate it and return the integer result.

- Valid operators are `+`, `-`, `*`, and `/`.
- Each operand is an integer (may be negative, e.g. `"-11"`).
- Division between two integers **truncates toward zero**.
- There will be no division by zero.
- The input is always a valid RPN expression, and all intermediate results fit in
  a 32-bit integer.

**Example 1:** `["2","1","+","3","*"]` → `9` (`(2 + 1) * 3`)

**Example 2:** `["4","13","5","/","+"]` → `6` (`4 + (13 / 5)`)

**Example 3:** `["10","6","9","3","+","-11","*","/","*","17","+","5","+"]` → `22`

**Constraints:**
- `1 <= tokens.length <= 10^4`
- `tokens[i]` is an operator or an integer in `[-200, 200]`.

**Signature:** `int evalRPN(vector<string>& tokens)`

**Watch out:** `"-11"` starts with `-` but is a number, not an operator. Also, in
Python `//` floors instead of truncating — test 3 catches that.
