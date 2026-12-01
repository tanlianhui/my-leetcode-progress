# 342. Power of Four

**Difficulty:** Easy · **Topics:** Math, Bit Manipulation, Recursion · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/power-of-four/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 13.6% | 2026-11-04 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n < 1: return False
        while True:
            if n == 1: return True
            if n % 4 != 0: return False 
            n //= 4
```

## Complexity
_To add._

## Notes
_To add._
