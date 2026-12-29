# 3894. Traffic Signal Color

**Difficulty:** Easy · **Topics:** Math, String, Simulation · **Status:** ✅
**Link:** https://leetcode.com/problems/traffic-signal-color/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.16 MB | 49.19% | 2026-12-29 | 1 |
<!-- stats:end -->

## Summary
Map a signal timer to a colour: 0 → Green, 30 → Orange, 31..90 → Red, anything else → Invalid.

## My attempts
Accepted on the first try.

## Final solution
```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0: return "Green"
        if timer == 30: return "Orange"
        if 30 < timer <= 90: return "Red"
        return "Invalid"
```

## Complexity
Time O(1), space O(1).

## Notes
- Early returns mirror the statement line by line; no `elif` needed when every branch returns.
- Python chained comparison `30 < timer <= 90` reads like the maths.

## To do
