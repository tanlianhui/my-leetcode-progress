# 746. Min Cost Climbing Stairs

**Difficulty:** Easy · **Topics:** Array, Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/min-cost-climbing-stairs/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 70.9% | 19.2 MB | 78.7% | 2026-06-16 | 2 |
<!-- stats:end -->

## Summary
Minimum cost to reach the top of the stairs, paying each step's cost.

## Accepted solution
```python
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = dict()
        dp[len(cost)] = 0
        dp[len(cost)+1] = 0

        for step in range(len(cost)-1, -1, -1):
            dp[step] = cost[step] + min(dp[step+1], dp[step+2])
        
        return min(dp[0], dp[1])
```

## Complexity
DP from the top down. Time O(n), space O(n).

## Notes
_To add._
