# 1752. Check if Array Is Sorted and Rotated

**Difficulty:** Easy · **Topics:** Array · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 8.2% | 2026-06-05 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def check(self, nums: List[int]) -> bool:
        nums_sorted = nums.copy()
        nums_sorted.sort()
        
        if nums == nums_sorted:
            return True 

        for i in range(len(nums)):
            if nums_sorted[i:] + nums_sorted[:i] == nums:
                return True
        
        return False
```

## Complexity
_To add._

## Notes
_To add._
