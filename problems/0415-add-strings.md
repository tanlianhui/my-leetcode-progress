# 415. Add Strings

**Difficulty:** Easy · **Topics:** Math, String, Simulation · **Status:** ✅ Solved (slicing and index-pointer versions)
**Link:** https://leetcode.com/problems/add-strings/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 4 ms | 78.7% | 19.5 MB | 20.8% | 2026-11-05 | 3 |
<!-- stats:end -->

## Summary
Add two non-negative integers given as strings, without converting them to ints directly.

## Solution 1: reverse and slice (passes)
```python
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        if num1 == "0": return num2
        if num2 == "0": return num1

        num1 = num1[::-1]
        num2 = num2[::-1]
        res = ""
        carry = 0
        while num1 or num2 or carry:
            if not num1: num1 = "0"
            if not num2: num2 = "0"
            digit_sum = int(num1[0]) + int(num2[0]) + carry
            d, carry = digit_sum % 10, digit_sum // 10
            res += str(d)

            num1 = num1[1:]
            num2 = num2[1:]

        return res[::-1]
```
Correct, but `num1[1:]` copies the remaining string every step, so O(n²).

## Solution 2: index pointers, O(max(n, m))
```python
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        res = []
        i, j, carry = len(num1)-1, len(num2)-1, 0
        while i >= 0 or j >= 0 or carry:
            a = int(num1[i]) if i >= 0 else 0
            b = int(num2[j]) if j >= 0 else 0
            carry, d = divmod(a + b + carry, 10)
            res.append(str(d))
            i -= 1
            j -= 1
        return "".join(res[::-1])
```
Bugs fixed on the way: start index was one past the end; guard checked `i < len` (negative indices silently wrap); loop condition used strings that no longer shrank; `join` got ints.

Tests: `"0"+"0"` → `"0"`, `"11"+"123"` → `"134"`, `"456"+"77"` → `"533"`, `"999"+"1"` → `"1000"`.

## Notes
- `carry, d = divmod(x, 10)`: quotient first.
- Strict reading of the rules: `ord(c) - ord("0")` instead of `int(c)`.
- Same loop solves LC67 (Add Binary) in base 2.
