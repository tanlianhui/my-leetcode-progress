# 2567. Minimum Score by Changing Two Elements

**Difficulty:** Medium · **Topics:** Array, Greedy, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-score-by-changing-two-elements/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 34 ms | 50.3% | 31.3 MB | 28.1% | 2026-11-19 | 4 |
<!-- stats:end -->

## Summary
Min (max − min) after changing two elements.

## Accepted solution
```python
class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()
        return min(
            nums[-2] - nums[1], # the smallest and the largest are changed
            nums[-1] - nums[2], # the two smallest changed to the third smallest
            nums[-3] - nums[0]  # the two largest are changed to the third largest
        )
```

## Complexity
Sort, then try the three ways to drop two extremes. Time O(n log n), space O(n) worst case for the sort.

## Notes
_To add._
