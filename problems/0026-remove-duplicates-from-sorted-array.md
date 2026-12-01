# 26. Remove Duplicates from Sorted Array

**Difficulty:** Easy · **Topics:** Array, Two Pointers · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/remove-duplicates-from-sorted-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 72 ms | 5.4% | 18.6 MB | 100.0% | 2024-01-17 | 1 |
<!-- stats:end -->

## Summary
Remove duplicates in place from a sorted array; return how many unique values remain.

## Accepted solution
```python
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        j = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i-1]:
                nums[j] = nums[i]
                j += 1
        return j
```

## Complexity
Read/write pointers. Time O(n), space O(1).

## Notes
_To add._
