# 3633. Earliest Finish Time for Land and Water Rides I

**Difficulty:** Easy · **Topics:** Array, Two Pointers, Binary Search, Greedy, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 205 ms | 48.6% | 19.4 MB | 27.4% | 2026-06-02 | 2 |
<!-- stats:end -->

## Summary
Earliest finish riding one land and one water ride in either order.

## Accepted solution
```python
class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        earliestPossibleTime = 100000
        # land first
        for i in range(len(landStartTime)):
            for j in range(len(waterStartTime)):
                landTime = landStartTime[i] + landDuration[i]
                if landTime >= waterStartTime[j]:
                    totalTime = landTime + waterDuration[j]
                else:
                    totalTime = waterStartTime[j] + waterDuration[j]
                if totalTime < earliestPossibleTime:
                    earliestPossibleTime = totalTime

        # water first
        for j in range(len(waterStartTime)):
            for i in range(len(landStartTime)):
                waterTime = waterStartTime[j] + waterDuration[j]
                if waterTime >= landStartTime[i]:
                    totalTime = waterTime + landDuration[i]
                else:
                    totalTime = landStartTime[i] + landDuration[i]
                if totalTime < earliestPossibleTime:
                    earliestPossibleTime = totalTime

        return earliestPossibleTime
```

## Complexity
Try every pair both ways. Time O(n·m), space O(1).

## Notes
_To add._
