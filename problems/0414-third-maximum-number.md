# 414. Third Maximum Number

**Difficulty:** Easy · **Topics:** Array, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/third-maximum-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 58.4% | 20.6 MB | 24.0% | 2026-11-05 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = list(set(nums))
        nums.sort()
        return max(nums) if len(nums) < 3 else nums[-3]
```

## Complexity
_To add._

## Notes
_To add._
