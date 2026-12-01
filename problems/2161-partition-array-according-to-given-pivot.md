# 2161. Partition Array According to Given Pivot

**Difficulty:** Medium · **Topics:** Array, Two Pointers, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/partition-array-according-to-given-pivot/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 13 ms | 99.6% | 33.9 MB | 28.9% | 2026-06-08 | 1 |
<!-- stats:end -->

## Summary
Reorder around a pivot: smaller, equal, then larger, keeping relative order.

## Accepted solution
```python
class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        left, right, equal = [], [], []
        for num in nums:
            if num < pivot:
                left.append(num)
            elif num > pivot:
                right.append(num)
            else:
                equal.append(num)

        return left + equal + right
```

## Complexity
Three lists. Time O(n), space O(n).

## Notes
_To add._
