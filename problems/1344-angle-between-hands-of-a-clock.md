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
Smaller angle between a clock's hour and minute hands.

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
Hour hand moves 30°/hour plus 0.5°/minute, minute hand 6°/minute. Time O(1), space O(1).

## Notes
_To add._
