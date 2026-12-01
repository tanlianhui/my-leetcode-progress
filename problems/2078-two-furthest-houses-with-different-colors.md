# 2078. Two Furthest Houses With Different Colors

**Difficulty:** Easy · **Topics:** Array, Greedy · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/two-furthest-houses-with-different-colors/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 65.9% | 2026-06-09 | 1 |
<!-- stats:end -->

## Summary
Largest distance between two houses with different colours.

## Accepted solution
```python
class Solution:
    def maxDistance(self, colors: List[int]) -> int:
        for i in range(0, len(colors), 1):
            if colors[-1] != colors[i]:
                differ_from_rightmost = len(colors) - i - 1
                break

        for i in range(len(colors) - 1, -1, -1):
            if colors[0] != colors[i]:
                differ_from_leftmost = i
                break

        print(differ_from_rightmost, differ_from_leftmost)
        return max(differ_from_rightmost, differ_from_leftmost)
```

## Complexity
The answer involves the first or last house; scan from each end. Time O(n), space O(1). Leftover `print`.

## Notes
_To add._
