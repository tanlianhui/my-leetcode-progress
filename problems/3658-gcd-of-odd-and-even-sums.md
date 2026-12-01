# 3658. GCD of Odd and Even Sums

**Difficulty:** Easy · **Topics:** Math, Number Theory · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/gcd-of-odd-and-even-sums/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 63.1% | 2026-07-15 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        sumOdd = n**2
        sumEven = (n+1) * n
        return gcd(sumOdd, sumEven)
```

## Complexity
_To add._

## Notes
_To add._
