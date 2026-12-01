# 191. Number of 1 Bits

**Difficulty:** Easy · **Topics:** Divide and Conquer, Bit Manipulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/number-of-1-bits/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 11.9% | 2026-11-03 | 1 |
<!-- stats:end -->

## Summary
Count the 1 bits in an integer's binary form.

## Accepted solution
```python
class Solution:
    def hammingWeight(self, n: int) -> int:
        return format(n, 'b').count("1")
```

## Complexity
Binary string + `count`. Time O(32) = O(1), space O(1).

## Notes
_To add._
