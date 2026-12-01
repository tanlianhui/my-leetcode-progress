# 1. Two Sum

**Difficulty:** Easy · **Topics:** Array, Hash Table · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/two-sum/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 20.3 MB | 57.9% | 2026-09-16 | 8 |
<!-- stats:end -->

## Summary
Return the indices of the two numbers that add up to `target`.

## Accepted solution
```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mp = dict()

        for i in range(len(nums)):
            if target - nums[i] in mp:
                return [i, mp[target - nums[i]]]
            mp[nums[i]] = i
```

## Complexity
Time O(n), space O(n): one pass with a value → index dict.

## Notes
_To add._
