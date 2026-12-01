# 3736. Minimum Moves to Equal Array Elements III

**Difficulty:** Easy · **Topics:** Array, Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 26.3% | 2026-11-03 | 3 |
<!-- stats:end -->

## Summary
Fewest +1 operations to make all elements equal.

## Accepted solution
```python
class Solution:
    def minMoves(self, nums: List[int]) -> int:
        return max(nums) * len(nums) - sum(nums)
```

## Complexity
Raise everything to the max: `max·n − sum`. Time O(n), space O(1).

## Notes
_To add._
