# 326. Power of Three

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/power-of-three/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 18 ms | 55.6% | 19.4 MB | 15.3% | 2026-11-03 | 1 |
<!-- stats:end -->

## Summary
Return whether `n` is a power of 3.

## Solution
```python
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n < 1: return False
        while n != 1:
            if n % 3 == 0:
                n //= 3
            else:
                return False
        return True
```

## Complexity
Time O(log₃ n), space O(1).

## Notes
- Compared with a version using `while n > 0` + `break`: same results, but there the loop condition never actually fails. Mine puts the goal in the loop condition and returns as soon as the answer is known.

## To do: O(1) without loops
- What's the largest power of 3 that fits in a 32-bit signed int?
- 3 is prime. If `n` is a power of 3, what is that big number `% n`?
