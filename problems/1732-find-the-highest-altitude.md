# 1732. Find the Highest Altitude

**Difficulty:** Easy · **Topics:** Array, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-the-highest-altitude/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 6.7% | 2026-06-22 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        highest = 0
        curr = 0
        for g in gain:
            curr += g
            highest = max(curr, highest)
        return highest
```

## Complexity
_To add._

## Notes
_To add._
