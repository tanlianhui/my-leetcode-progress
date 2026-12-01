# 349. Intersection of Two Arrays

**Difficulty:** Easy · **Topics:** Array, Hash Table, Two Pointers, Binary Search, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/intersection-of-two-arrays/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 78.2% | 2026-11-04 | 3 |
<!-- stats:end -->

## Summary
Unique values that appear in both arrays.

## Accepted solution
```python
class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1) & set(nums2))
```

## Complexity
Set intersection. Time O(m + n), space O(m + n).

## Notes
_To add._
