# 509. Fibonacci Number

**Difficulty:** Easy · **Topics:** Math, Dynamic Programming, Recursion, Memoization · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/fibonacci-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 47 ms | 63.8% | 19.2 MB | 27.3% | 2026-07-07 | 4 |
<!-- stats:end -->

## Summary
n-th Fibonacci number.

## Accepted solution
```python
class Solution:
    def fib(self, n: int) -> int:
        dp = [0] * (n+2)
        dp[0] = 0
        dp[1] = 1

        if n < 2:
            return dp[n]

        for i in range(2, n + 1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]
```

## Complexity
Bottom-up DP. Time O(n), space O(n).

## Notes
_To add._
