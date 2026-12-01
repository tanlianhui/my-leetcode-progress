# 7. Reverse Integer

**Difficulty:** Medium · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reverse-integer/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 50 ms | 0.8% | 19.1 MB | 88.3% | 2026-09-14 | 3 |
<!-- stats:end -->

## Summary
Reverse the digits of a 32-bit signed integer; return 0 if the result overflows.

## Accepted solution
```python
class Solution:
    def reverse(self, x: int) -> int:
        s = int(str(abs(x))[::-1])
        if x<0: s=-s
        return s if -2**31<s<2**31-1 else 0
```

## Complexity
String reversal. Time O(d), space O(d), d = number of digits.

## Notes
_To add._
