# 1288. Remove Covered Intervals

**Difficulty:** Medium · **Topics:** Array, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/remove-covered-intervals/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 9568 ms | 5.2% | 19.8 MB | 7.0% | 2026-07-06 | 3 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        cp = intervals.copy()
        ct = 0
        for current_id in range(len(intervals)):
            for target_id in range(current_id):
                if intervals[current_id][0] <= intervals[target_id][0] and intervals[current_id][1] >= intervals[target_id][1]:
                    ct += 1
                    if intervals[target_id] in cp:
                        cp.remove(intervals[target_id])
                    continue
                if intervals[current_id][0] >= intervals[target_id][0] and intervals[current_id][1] <= intervals[target_id][1]:
                    ct += 1
                    if intervals[current_id] in cp:
                        cp.remove(intervals[current_id])
                    continue
        return len(cp)
```

## Complexity
_To add._

## Notes
_To add._
