# 27. Remove Element

**Difficulty:** Easy · **Topics:** Array, Two Pointers · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/remove-element/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 36 ms | 0.1% | 17.2 MB | 100.0% | 2024-01-17 | 2 |
<!-- stats:end -->

## Summary
Remove every copy of `val` in place; return the new length.

## Accepted solution
```python
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        ct = 0
        dummy = nums
        for i in dummy:
            if i != val:
                nums[ct] = i
                ct += 1
        return ct
```

## Complexity
Write pointer. Time O(n), space O(1).

## Notes
_To add._
