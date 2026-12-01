# 3904. Smallest Stable Index II

**Difficulty:** Medium · **Topics:** Array, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/smallest-stable-index-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 169 ms | 54.6% | 33.4 MB | 8.8% | 2026-09-07 | 3 |
<!-- stats:end -->

## Summary
Same as 3903 with larger inputs.

## Accepted solution
```python
class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        prefMax, suffMin = [0]*n, [10**9]*(n+1)
        largest = 0
        for i in range(n):
            if nums[i] > largest:
                largest = nums[i]
            prefMax[i] = largest
        for i in range(n-1, -1, -1):
            suffMin[i] = min(nums[i], suffMin[i+1])

        for i in range(n):
            if prefMax[i] - suffMin[i] <= k:
                return i
        return -1
```

## Complexity
Precompute prefix max and suffix min. Time O(n), space O(n).

## Notes
_To add._
