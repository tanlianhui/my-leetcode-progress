# 462. Minimum Moves to Equal Array Elements II

**Difficulty:** Medium · **Topics:** Array, Math, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 5 ms | 25.5% | 20.1 MB | 97.5% | 2026-11-02 | 5 |
<!-- stats:end -->

## Summary
Fewest ±1 moves to make all elements equal.

## Accepted solution
```python
class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        if len(nums) == 1: return 0
        cand = int(median(nums))
        return sum([abs(i - cand) for i in nums])
```

## Complexity
Move everything to the median. `median` sorts: time O(n log n), space O(n).

## Notes
_To add._
