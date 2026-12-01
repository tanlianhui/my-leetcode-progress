# 1464. Maximum Product of Two Elements in an Array

**Difficulty:** Easy · **Topics:** Array, Sorting, Heap (Priority Queue) · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.5 MB | 6.3% | 2026-07-27 | 2 |
<!-- stats:end -->

## Summary
Max of `(a−1)·(b−1)` over two different elements.

## Accepted solution
```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        return (nums[-1]-1) * (nums[-2]-1)
```

## Complexity
Sort and take the top two. Time O(n log n); one pass tracking the top two would be O(n).

## Notes
_To add._
