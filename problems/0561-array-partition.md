# 561. Array Partition

**Difficulty:** Easy · **Topics:** Array, Greedy, Sorting, Counting Sort · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/array-partition/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 25 ms | 65.7% | 21.3 MB | 87.5% | 2026-11-09 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        return sum(nums[::2])
```

## Complexity
_To add._

## Notes
_To add._
