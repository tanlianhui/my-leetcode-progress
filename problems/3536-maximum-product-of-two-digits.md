# 3536. Maximum Product of Two Digits

**Difficulty:** Easy · **Topics:** Math, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-product-of-two-digits/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 65.7% | 2026-07-27 | 3 |
<!-- stats:end -->

## Summary
Largest product of two digits of n.

## Accepted solution
```python
class Solution:
    def maxProduct(self, n: int) -> int:
        first, second = 0, 0
        while n > 0:
            digit = n % 10
            if digit >= first:
                second = first
                first = digit
            elif digit > second:
                second = digit
            n = n // 10
        return first * second
```

## Complexity
Track the top two digits. Time O(d), space O(1).

## Notes
_To add._
