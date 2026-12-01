# 453. Minimum Moves to Equal Array Elements

**Difficulty:** Medium · **Topics:** Array, Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-moves-to-equal-array-elements/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 98.0% | 20.3 MB | 72.5% | 2026-11-02 | 1 |
<!-- stats:end -->

## Summary
Fewest moves to make all elements equal, where a move adds 1 to n−1 elements.

## Accepted solution
```python
class Solution:
    def minMoves(self, nums: list[int]) -> int:
        return sum(nums) - min(nums) * len(nums)
```

## Complexity
Equivalent to lowering one element: `sum − min·n`. Time O(n), space O(1).

## Notes
_To add._
