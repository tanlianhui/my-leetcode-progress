# 486. Predict the Winner

**Difficulty:** Medium · **Topics:** Array, Math, Dynamic Programming, Recursion, Minimax, Game Theory, Zero-Sum Game · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/predict-the-winner/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 78.9% | 2026-08-03 | 2 |
<!-- stats:end -->

## Summary
Two players take from either end; can player 1 finish with at least as much as player 2?

## Accepted solution
```python
class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [[0] * n for _ in range(n)]

        for i in range(n):
            dp[i][i] = nums[i]
        for length in range(2, n + 1):      # 子陣列長度 2, 3, ..., n
            for i in range(n - length + 1): # 起點
                j = i + length - 1          # 終點
                dp[i][j] = max(
                    nums[i] - dp[i+1][j],
                    nums[j] - dp[i][j-1]
                )
        return dp[0][n-1] >= 0
```

## Complexity
Interval DP on score difference. Time O(n²), space O(n²).

## Notes
_To add._
