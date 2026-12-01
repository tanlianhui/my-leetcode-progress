# 3903. Smallest Stable Index I

**Difficulty:** Easy · **Topics:** Array, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/smallest-stable-index-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 11 ms | 26.9% | 19.3 MB | 15.8% | 2026-09-04 | 4 |
<!-- stats:end -->

## Summary
Smallest index where max(prefix) − min(suffix) ≤ k.

## Accepted solution
```python
class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        if len(nums) == 1: return 0
        for i in range(len(nums)):
            if nums[:i+1] and nums[i:] and max(nums[:i+1]) - min(nums[i:]) <= k: 
                return i
        return -1
```

## Complexity
Recomputes max/min of slices per index. Time O(n²), space O(n).

## Notes
_To add._
