# 3954. Sum of Compatible Numbers in Range I

**Difficulty:** Easy · **Topics:** Dynamic Programming, Bit Manipulation, Enumeration · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/sum-of-compatible-numbers-in-range-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 52.1% | 19.3 MB | 32.9% | 2026-06-16 | 1 |
<!-- stats:end -->

## Summary
Sum of integers in [n−k, n+k] that share no set bits with n.

## Accepted solution
```python
class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        total = 0
        for digit in range(n-k, n+k+1):
            if digit > 0 and (n & digit) == 0:
                total += digit
        return total
```

## Complexity
Check each with `&`. Time O(k), space O(1).

## Notes
_To add._
