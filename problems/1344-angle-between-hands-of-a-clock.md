# 1344. Angle Between Hands of a Clock

**Difficulty:** Medium · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/angle-between-hands-of-a-clock/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 79.0% | 2026-06-18 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        hour_angle = (hour % 12) * 30 + minutes / 60 * 30
        minute_angle = minutes * 6

        diff = abs(minute_angle - hour_angle)

        return diff if diff < 180 else 360 - diff
```

## Complexity
_To add._

## Notes
_To add._
