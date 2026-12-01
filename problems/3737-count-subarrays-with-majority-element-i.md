# 3737. Count Subarrays With Majority Element I

**Difficulty:** Medium · **Topics:** Array, Hash Table, Divide and Conquer, Segment Tree, Merge Sort, Counting, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-subarrays-with-majority-element-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1323 ms | 73.4% | 19.4 MB | 53.9% | 2026-06-25 | 2 |
<!-- stats:end -->

## Summary
Count subarrays where `target` is a strict majority.

## Accepted solution
```python
class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        total = 0
        for left in range(len(nums)):
            ct = 0
            for right in range(left, len(nums)):
                if nums[right] == target:
                    ct += 1
                else:
                    ct -= 1
                if ct > 0: # strict
                    total += 1

        return total
```

## Complexity
Try every start with a running +1/−1 balance. Time O(n²), space O(1).

## Notes
_To add._
