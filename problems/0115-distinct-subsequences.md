# 115. Distinct Subsequences

**Difficulty:** Hard · **Topics:** String, Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/distinct-subsequences/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 368 ms | 60.4% | 75.8 MB | 36.0% | 2026-09-07 | 1 |
<!-- stats:end -->

## Summary
Count the distinct subsequences of `s` that equal `t`.

## Accepted solution
```python
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [[0] * (len(t)+1) for _ in range(len(s)+1)]
        for i in range(len(s)+1):
            dp[i][0] = 1

        for i in range(len(s)):
            for j in range(len(t)):
                if s[i] == t[j]:
                    dp[i+1][j+1] = dp[i][j] + dp[i][j+1]
                else:
                    dp[i+1][j+1] = dp[i][j+1]
        return dp[len(s)][len(t)]
```

## Complexity
2D DP over prefixes. Time O(m·n), space O(m·n).

## Notes
_To add._
