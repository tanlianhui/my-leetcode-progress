# 4. Median of Two Sorted Arrays

**Difficulty:** Hard · **Topics:** Array, Binary Search, Divide and Conquer · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/median-of-two-sorted-arrays/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.5 MB | 50.3% | 2026-09-16 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        nums = nums1 + nums2
        nums.sort()
        n = len(nums)
        if n % 2 == 0:
            return (nums[n//2-1] +  nums[n//2]) / 2
        else:
            return nums[n//2]
```

## Complexity
_To add._

## Notes
_To add._
