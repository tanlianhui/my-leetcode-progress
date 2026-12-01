# 3689. Maximum Total Subarray Value I

**Difficulty:** Medium · **Topics:** Array, Greedy · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-total-subarray-value-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 11 ms | 71.6% | 26.4 MB | 66.3% | 2026-06-09 | 1 |
<!-- stats:end -->

## Summary
Max total value of k subarrays where a subarray's value is max − min.

## Accepted solution
```python
class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        return k*(max(nums)-min(nums))
```

## Complexity
Picking the whole array k times is optimal: k·(max − min). Time O(n), space O(1).

## Notes
_To add._
