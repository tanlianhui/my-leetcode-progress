# 268. Missing Number

**Difficulty:** Easy · **Topics:** Array, Hash Table, Math, Binary Search, Bit Manipulation, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/missing-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 20.3 MB | 64.4% | 2026-11-04 | 2 |
<!-- stats:end -->

## Summary
Find the one number missing from 0..n.

## Accepted solution
```python
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        return len(nums) * (len(nums) + 1) // 2 - sum(nums)
```

## Complexity
Expected sum minus actual sum. Time O(n), space O(1).

## Notes
_To add._
