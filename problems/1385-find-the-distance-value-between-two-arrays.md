# 1385. Find the Distance Value Between Two Arrays

**Difficulty:** Easy · **Topics:** Array, Binary Search, Sorting · **Status:** ✅ Solved (two loops) · binary search optional
**Link:** https://leetcode.com/problems/find-the-distance-value-between-two-arrays/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 17 ms | 60.3% | 19.1 MB | 90.7% | 2026-11-05 | 1 |
<!-- stats:end -->

## Summary
Count elements of `arr1` that have no element of `arr2` within distance `d`.

## Solution
Two nested loops, O(n·m). Arrays are at most 500 long, so it passes.

```python
from bisect import bisect_left

class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        ct = 0
        for i in arr1:
            for j in arr2:
                if abs(i-j) <= d:
                    ct += 1
                    break
        return len(arr1) - ct
```
Counts elements that **do** have a close neighbour, then subtracts from the total. The `bisect_left` import is unused here.

## Optional: binary search, O((n + m) log m)
1. Sort `arr2` once.
2. For each `x` in `arr1`, find its insertion position `p` (`bisect_left`).
3. Only `arr2[p-1]` and `arr2[p]` can be closest. Guard both edges: `p == 0` (no left neighbour; `arr2[-1]` silently wraps) and `p == len(arr2)` (no right neighbour).

One-lookup variant: search for `x - d` instead, then check whether that element is also `<= x + d`.

Test: `arr1 = [4,5,8], arr2 = [10,9,1,8], d = 2` → 2.
