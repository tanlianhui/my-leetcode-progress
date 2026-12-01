# 70. Climbing Stairs

**Difficulty:** Easy · **Topics:** Math, Dynamic Programming, Memoization · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/climbing-stairs/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 37 ms | 0.1% | 17.2 MB | 100.0% | 2024-01-18 | 3 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def climbStairs(self, n: int) -> int:
        a = [x for x in range(n)]
        if n <= 2:
            return n

        a[0] = 1 # n = 1 
        a[1] = 2 # n = 2
        
        for i in range(2,len(a)):
            a[i] = a[i-1] + a[i-2]
        return a[n-1]
```

## Complexity
_To add._

## Notes
_To add._
