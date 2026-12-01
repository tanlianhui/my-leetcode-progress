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
GCD of the sum of the first n odd numbers and of the first n even numbers.

## Accepted solution
```python
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        sumOdd = n**2
        sumEven = (n+1) * n
        return gcd(sumOdd, sumEven)
```

## Complexity
Closed forms n² and n(n+1). Time O(log n), space O(1).

## Notes
_To add._
