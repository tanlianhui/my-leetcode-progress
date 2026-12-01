# 35. Search Insert Position

**Difficulty:** Easy · **Topics:** Array, Binary Search · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/search-insert-position/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 60 ms | 0.3% | 18 MB | 100.0% | 2024-01-17 | 5 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if target not in nums:
            nums.append(target)
            nums.sort()
        return nums.index(target)
```

## Complexity
_To add._

## Notes
_To add._
