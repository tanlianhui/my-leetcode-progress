# 3876. Construct Uniform Parity Array II

**Difficulty:** Medium · **Topics:** Array, Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/construct-uniform-parity-array-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 9 ms | 97.6% | 35.2 MB | 52.6% | 2026-09-03 | 5 |
<!-- stats:end -->

## Summary
Can all elements be made the same parity (version II)?

## Accepted solution
```python
class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        if min(nums1) % 2: return True # smallest is odd, any even number can subtract this odd number to become odd in nums2
        for n in nums1:
            if n % 2: return False
        return True
```

## Complexity
Possible if the smallest is odd or all are even. Time O(n), space O(1).

## Notes
_To add._
