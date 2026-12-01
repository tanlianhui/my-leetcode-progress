# 1137. N-th Tribonacci Number

**Difficulty:** Easy · **Topics:** Math, Dynamic Programming, Memoization · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/n-th-tribonacci-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19 MB | 86.8% | 2026-06-16 | 1 |
<!-- stats:end -->

## Summary
n-th Tribonacci number (each term is the sum of the previous three).

## Accepted solution
```python
class Solution:
    def tribonacci(self, n: int) -> int:
        F = [0, 1, 1]
        for i in range(3, n+1):
            F.append(F[i-3] + F[i-2] + F[i-1])
        return F[n]
```

## Complexity
Bottom-up list. Time O(n), space O(n).

## Notes
_To add._
