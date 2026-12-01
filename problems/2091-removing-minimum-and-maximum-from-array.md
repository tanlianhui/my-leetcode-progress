# 2091. Removing Minimum and Maximum From Array

**Difficulty:** Medium · **Topics:** Array, Greedy · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/removing-minimum-and-maximum-from-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 12 ms | 96.7% | 33.5 MB | 44.2% | 2026-09-02 | 2 |
<!-- stats:end -->

## Summary
Fewest deletions from either end to remove both the min and the max.

## Accepted solution
```python
class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        min_id = nums.index(min(nums))
        max_id = nums.index(max(nums))
        return min(
            max(min_id, max_id) + 1, # both at left
            len(nums) - min(min_id, max_id), # both at right
            min(min_id, max_id) + 1 + len(nums) - max(min_id, max_id)
        )
```

## Complexity
Three cases (both from left, both from right, one each). Time O(n), space O(1).

## Notes
_To add._
