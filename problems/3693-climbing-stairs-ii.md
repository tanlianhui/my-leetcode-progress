# 3693. Climbing Stairs II

**Difficulty:** Medium · **Topics:** Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/climbing-stairs-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 779 ms | 18.2% | 33.3 MB | 71.7% | 2026-11-10 | 1 |
<!-- stats:end -->

## Summary
Steps 0..n. From step `i` you can jump 1, 2 or 3 steps; jumping to `j` costs `costs[j] + (j - i)²` (`costs` is 1-indexed in the statement). Find the minimum cost to reach step `n`.

## Final solution
```python
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp = [0] * (n + 1)
        for j in range(1, n+1):
            dp[j] = float('inf')
            for i in range(max(j-3, 0),j):
                dp[j] = min(dp[j], dp[i] + costs[j-1] + (j - i) ** 2)

        return dp[n]
```
`dp` for `n = 4, costs = [1,2,3,4]`: `[0, 2, 5, 9, 13]` → answer 13.

## Complexity
Time O(n), space O(n).

## Mistakes fixed along the way
- Special-cased `dp[1]` without the jump cost; starting the loop at `j = 1` lets the formula handle it.
- `n = len(costs)` overwrote a parameter for nothing.
- `for j in range(1, j+1)` with `j = 1`: `range` is built once, so the loop ran only once.
- `costs[j]` read the next step's cost (statement is 1-indexed, list is 0-indexed) and crashed at `j = n`.

## Notes
- Recurrence: `dp[j] = min over i in {j-3, j-2, j-1}, i >= 0, of dp[i] + cost(j) + (j-i)²`.
- `dp[j]` needs only the last 3 values, so O(1) space is possible (like Fibonacci / LC70).
