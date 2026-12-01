# 88. Merge Sorted Array

**Difficulty:** Easy · **Topics:** Array, Two Pointers, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/merge-sorted-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 45 ms | 1.7% | 17.2 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Merge sorted `nums2` into sorted `nums1` in place.

## Accepted solution
```python
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for i in range(n):
            nums1[m+i] = nums2[i]
        nums1.sort()
```

## Complexity
Copy then sort. Time O((m+n) log(m+n)), space O(m+n) worst case for the sort.

## Notes
_To add._
