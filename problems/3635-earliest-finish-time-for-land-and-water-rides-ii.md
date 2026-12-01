# 3635. Earliest Finish Time for Land and Water Rides II

**Difficulty:** Medium · **Topics:** Array, Two Pointers, Binary Search, Greedy, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 150 ms | 28.2% | 35.1 MB | 30.2% | 2026-06-03 | 2 |
<!-- stats:end -->

## Summary
Same as 3633 with larger inputs.

## Accepted solution
```python
class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        earliestPossibleTime = landStartTime[0] + landDuration[0] + waterStartTime[0] + waterDuration[0]
        
        finish1 = min([landStartTime[i] + landDuration[i]] for i in range(len(landStartTime)))[0]
        finish2 = min([waterStartTime[j] + waterDuration[j]] for j in range(len(waterStartTime)))[0]

        print(finish1)
        for j in range(len(waterStartTime)):
            if finish1 >= waterStartTime[j]:
                candidate = finish1 + waterDuration[j]
            else:
                candidate = waterStartTime[j] + waterDuration[j]
            if candidate < earliestPossibleTime:
                earliestPossibleTime = candidate
        
        for i in range(len(landStartTime)):
            if finish2 >= landStartTime[i]:
                candidate = finish2 + landDuration[i]
            else:
                candidate = landStartTime[i] + landDuration[i]
            if candidate < earliestPossibleTime:
                earliestPossibleTime = candidate
        
        return earliestPossibleTime
```

## Complexity
Use the earliest-finishing ride of one type, then try every ride of the other type, both orders. Time O(n + m), space O(1). Leftover `print`.

## Notes
_To add._
