# 3699. Number of ZigZag Arrays I

**Difficulty:** Hard · **Topics:** Dynamic Programming, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/number-of-zigzag-arrays-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 8181 ms | 39.9% | 19.5 MB | 40.6% | 2026-06-23 | 6 |
<!-- stats:end -->

## Summary
Count zig-zag arrays of length n with values in [l, r] (mod 1e9+7).

## Accepted solution
```python
class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 1000000007

        # dp[v][direction] = number of valid arrays of length i ending with value v and last move direction

        size = r - l + 1
        dp_up = [(v - l) % MOD for v in range(l, r+1)]
        dp_down = [(r - v) % MOD for v in range(l, r+1)]
        # up is 1, down is 0

        # outer loop from 3 to n
        for pos in range(3, n+1):
            new_up = [0] * size
            new_down = [0] * size

            prefix = 0
            for i in range(size):
                new_up[i] = prefix
                prefix = (prefix + dp_down[i]) % MOD

            suffix = 0
            for i in range(size-1, -1, -1):
                new_down[i] = suffix
                suffix = (suffix + dp_up[i]) % MOD

            dp_up, dp_down = new_up, new_down

        return sum(dp_up[i] + dp_down[i] for i in range(size)) % MOD
```

## Complexity
DP on last value and direction, using prefix/suffix sums per step. Time O(n·(r−l)), space O(r−l).

## Notes
_To add._
