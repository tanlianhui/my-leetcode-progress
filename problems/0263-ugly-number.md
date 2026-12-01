# 263. Ugly Number

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/ugly-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.4 MB | 17.2% | 2026-11-03 | 1 |
<!-- stats:end -->

## Summary
Does `n` have only 2, 3 and 5 as prime factors?

## Accepted solution
```python
class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0: return False
        if n == 1: return True
        while n != 1:
            if n % 2 == 0:
                n //= 2
            elif n % 3 == 0:
                n //= 3
            elif n % 5 == 0:
                n //= 5
            else:
                return False
        return True
```

## Complexity
Divide out 2, 3, 5. Time O(log n), space O(1).

## Notes
_To add._
