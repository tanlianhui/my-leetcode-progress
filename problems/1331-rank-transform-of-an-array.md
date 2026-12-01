# 1331. Rank Transform of an Array

**Difficulty:** Easy · **Topics:** Array, Hash Table, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/rank-transform-of-an-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 31 ms | 98.8% | 37.6 MB | 30.7% | 2026-07-13 | 2 |
<!-- stats:end -->

## Summary
Replace each value with its rank among the distinct values.

## Accepted solution
```python
class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        sorted_arr = list(set(arr))
        sorted_arr.sort()

        mp = dict()
        for i in range(len(sorted_arr)):
            mp[sorted_arr[i]] = i + 1

        return [mp[i] for i in arr]
```

## Complexity
Dedupe, sort, map value → rank. Time O(n log n), space O(n).

## Notes
_To add._
