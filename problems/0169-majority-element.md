# 169. Majority Element

**Difficulty:** Easy · **Topics:** Array, Hash Table, Divide and Conquer, Sorting, Counting, Boyer–Moore Majority Vote Algorithm · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/majority-element/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 95.4% | 21.6 MB | 17.5% | 2026-11-03 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        return nums[len(nums)//2]
```

## Complexity
_To add._

## Notes
_To add._
