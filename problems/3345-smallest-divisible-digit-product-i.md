# 3345. Smallest Divisible Digit Product I

**Difficulty:** Easy · **Topics:** Math, Enumeration · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/smallest-divisible-digit-product-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 22.5% | 19.5 MB | 17.5% | 2026-08-06 | 4 |
<!-- stats:end -->

## Summary
Smallest number ≥ n whose digit product is divisible by t.

## Accepted solution
```python
class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        for i in range(n, n+10):
            x = i
            product = 1
            while x > 0:
                product *= x%10
                x //= 10
            if product % t == 0:
                return i
```

## Complexity
Check at most 10 candidates (one of them contains a 0). Time O(1), space O(1).

## Notes
_To add._
