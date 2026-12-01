# 258. Add Digits

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved (loop and O(1) digital root)
**Link:** https://leetcode.com/problems/add-digits/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 86.8% | 2026-11-03 | 4 |
<!-- stats:end -->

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

## Solution 2: O(1) digital root
```python
class Solution:
    def addDigits(self, num: int) -> int:
        if num % 9:
            return num % 9
        elif num == 0:
            return 0
        else:
            return 9
```
- `10 % 9 == 1`, so every power of 10 is ≡ 1 (mod 9) and a number has the same remainder mod 9 as its digit sum.
- `% 9` gives 0–8; a remainder of 0 means the answer is 9, unless `num` is 0.
- Branch-free version to try: `1 + (num - 1) % 9` for `num > 0`. Check why it works on 9 and 18.
