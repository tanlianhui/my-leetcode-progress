# 3550. Smallest Index With Digit Sum Equal to Index

**Difficulty:** Easy · **Topics:** Array, Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/smallest-index-with-digit-sum-equal-to-index/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 46.6% | 2026-10-04 | 1 |
<!-- stats:end -->

## Summary
Smallest index whose element's digit sum equals the index.

## Accepted solution
```python
class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            digit_sum = 0
            num = nums[i]
            while num:
                digit_sum += num % 10
                num //= 10
                
            if digit_sum == i: return i
        return -1
```

## Complexity
Time O(n · d), space O(1).

## Notes
_To add._
