# 69. Sqrt(x)

**Difficulty:** Easy · **Topics:** Math, Binary Search, Newton's Method · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/sqrtx/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 39 ms | 22.3% | 17.1 MB | 100.0% | 2024-01-17 | 8 |
<!-- stats:end -->

## Summary
Integer square root (rounded down) without built-ins.

## Accepted solution
```python
class Solution:
    def mySqrt(self, x: int) -> int:
        left,right = 1,x
        while left <= right:
            mid = (left+right)//2
            if mid*mid == x:
                return mid
            elif mid*mid > x:
                right = mid - 1
            else:
                left = mid + 1
        return right
```

## Complexity
Binary search over 1..x. Time O(log x), space O(1).

## Notes
_To add._
