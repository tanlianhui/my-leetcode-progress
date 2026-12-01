# 3069. Distribute Elements Into Two Arrays I

**Difficulty:** Easy · **Topics:** Array, Two Pointers, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/distribute-elements-into-two-arrays-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 9.6% | 2026-08-20 | 1 |
<!-- stats:end -->

## Summary
Distribute numbers into two arrays by comparing their last elements, then concatenate.

## Accepted solution
```python
class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        arr1, arr2 = [nums[0]], [nums[1]]
        for n in nums[2:]:
            if arr1[-1] > arr2[-1]:
                arr1.append(n)
            else:
                arr2.append(n)

        return arr1+arr2
```

## Complexity
Time O(n), space O(n).

## Notes
_To add._
