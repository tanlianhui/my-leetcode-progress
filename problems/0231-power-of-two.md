# 231. Power of Two

**Difficulty:** Easy · **Topics:** Math, Bit Manipulation, Recursion · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/power-of-two/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 64.1% | 2026-11-03 | 4 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0: return False
        while n > 1:
            if n % 2 == 0:
                n //= 2
            else: 
                return False
        return True
```

## Complexity
_To add._

## Notes
_To add._
