# 217. Contains Duplicate

**Difficulty:** Easy · **Topics:** Array, Hash Table, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/contains-duplicate/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 11 ms | 91.9% | 33 MB | 36.1% | 2026-11-03 | 1 |
<!-- stats:end -->

## Summary
Does the array contain any duplicate value?

## Accepted solution
```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return False if len(set(nums)) == len(nums) else True
```

## Complexity
Compare set size with list size. Time O(n), space O(n).

## Notes
_To add._
