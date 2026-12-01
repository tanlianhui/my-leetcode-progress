# 628. Maximum Product of Three Numbers

**Difficulty:** Easy · **Topics:** Array, Math, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-product-of-three-numbers/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 19 ms | 76.3% | 20.1 MB | 88.6% | 2026-07-27 | 1 |
<!-- stats:end -->

## Summary
Largest product of any three numbers.

## Accepted solution
```python
class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        # top 1, 2, 3 or top 1, min 2, 3
        return max(nums[-1]*nums[-2]*nums[-3], nums[-1]*nums[0]*nums[1])
```

## Complexity
Sort; the answer is the top three, or the top one times the two most negative. Time O(n log n), space O(n) worst case for the sort.

## Notes
_To add._
