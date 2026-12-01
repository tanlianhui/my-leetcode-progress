# 2784. Check if Array is Good

**Difficulty:** Easy · **Topics:** Array, Hash Table, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/check-if-array-is-good/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 81.8% | 2026-06-09 | 1 |
<!-- stats:end -->

## Summary
Is the array a permutation of [1..n−1] with n appearing twice?

## Accepted solution
```python
class Solution:
    def isGood(self, nums: List[int]) -> bool:
        maximum = max(nums)
        base_n = [i for i in range(1, maximum+1)] + [maximum]
        nums.sort()
        if nums == base_n:
            return True
        return False
```

## Complexity
Sort and compare to the expected list. Time O(n log n), space O(n).

## Notes
_To add._
