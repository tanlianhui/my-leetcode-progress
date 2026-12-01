# 2089. Find Target Indices After Sorting Array

**Difficulty:** Easy · **Topics:** Array, Binary Search, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-target-indices-after-sorting-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 67.0% | 2026-10-20 | 1 |
<!-- stats:end -->

## Summary
Indices where `target` sits after sorting the array.

## Accepted solution
```python
class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        res = []
        nums.sort()
        for i, val in enumerate(nums):
            if val == target:
                res.append(i)
            elif val > target:
                break

        return res
```

## Complexity
Sort, then scan. Time O(n log n); counting smaller/equal elements would be O(n).

## Notes
_To add._
