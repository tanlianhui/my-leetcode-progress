# 415. Add Strings

**Difficulty:** Easy · **Topics:** Math, String, Simulation · **Status:** ✅ Solved (slicing version) · 🟡 index-pointer version unfinished
**Link:** https://leetcode.com/problems/add-strings/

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

## Latest attempt: index pointers
```python
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        res = []
        i, j, carry = len(num1), len(num2), 0
        while num1 or num2 or carry:
            a = num1[i] if i < len(num1) else 0
            b = num2[j] if j < len(num2) else 0
            carry, d = divmod(int(a) + int(b) + carry, 10)
            res.append(d)
            i -= 1
            j -= 1
        return "".join(res[::-1])
```

## To do
- Start index is one past the end. Where is the last digit?
- Guard checks the wrong side. `i` moves left; negative indices silently wrap in Python.
- Loop condition uses strings that no longer shrink. What actually moves now?
- `join` needs strings, not ints.

Tests: `"0"+"0"` → `"0"`, `"11"+"123"` → `"134"`, `"456"+"77"` → `"533"`, `"999"+"1"` → `"1000"`.

## Notes
- `carry, d = divmod(x, 10)`: quotient first.
- Strict reading of the rules: `ord(c) - ord("0")` instead of `int(c)`.
- Same loop solves LC67 (Add Binary) in base 2.
