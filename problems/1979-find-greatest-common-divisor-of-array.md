# 1979. Find Greatest Common Divisor of Array

**Difficulty:** Easy · **Topics:** Array, Math, Number Theory, Euclidean Algorithm, Greatest Common Divisor · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-greatest-common-divisor-of-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.4 MB | 21.5% | 2026-07-20 | 1 |
<!-- stats:end -->

## Summary
GCD of the array's smallest and largest numbers.

## Accepted solution
```python
class Solution:
    def findGCD(self, nums: List[int]) -> int:
        return gcd(min(nums), max(nums))
```

## Complexity
Time O(n + log(max)), space O(1).

## Notes
_To add._
