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
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        return len(nums) * (len(nums) + 1) // 2 - sum(nums)
```

## Complexity
_To add._

## Notes
_To add._
