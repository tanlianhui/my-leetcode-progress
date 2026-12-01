# 3783. Mirror Distance of an Integer

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/mirror-distance-of-an-integer/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 28.6% | 2026-06-09 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def mirrorDistance(self, n: int) -> int:
        return abs(int("".join(list(str(n))[::-1])) - n)
```

## Complexity
_To add._

## Notes
_To add._
