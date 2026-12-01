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
Index of `target` in a sorted array, or where it would be inserted.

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
`in` + `sort` + `index`: time O(n log n) when inserting, O(n) otherwise. Binary search would make it O(log n).

## Notes
_To add._
