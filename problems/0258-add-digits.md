# 258. Add Digits

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved (loop) · 🟡 O(1) formula not written yet
**Link:** https://leetcode.com/problems/add-digits/

## Summary
Repeatedly sum the digits of `num` until one digit remains.

## Solution: loop
```python
class Solution:
    def addDigits(self, num: int) -> int:
        while num // 10:
            x = num
            num = 0
            while x:
                num += x % 10
                x //= 10
        return num
```

## Complexity
O(log num) per pass, only a few passes.

## To do: O(1), no loops (digital root)
- Compare `num % 9` with `(digit sum) % 9` for a few numbers. What stays the same, and why? (Hint: `10 % 9 == 1`.)
- `% 9` gives 0–8, but answers are 1–9 (or 0 for `num = 0`). Which digit has remainder 0 but isn't 0?
- A common formula shifts by 1 before the mod and adds 1 back. Check it on 0, 9 and 18.
