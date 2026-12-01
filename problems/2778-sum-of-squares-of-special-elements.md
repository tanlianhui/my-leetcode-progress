# 2778. Sum of Squares of Special Elements 

**Difficulty:** Easy · **Topics:** Array, Enumeration · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/sum-of-squares-of-special-elements/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 87.3% | 2026-10-13 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0
        for i, v in enumerate(nums):
            if n % (i+1) == 0:
                total += v**2
                
        return total
```

## Complexity
_To add._

## Notes
_To add._
