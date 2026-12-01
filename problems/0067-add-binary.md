# 67. Add Binary

**Difficulty:** Easy · **Topics:** Math, String, Bit Manipulation, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/add-binary/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 50 ms | 4.0% | 17.5 MB | 100.0% | 2024-01-17 | 4 |
<!-- stats:end -->

## Summary
Add two binary strings.

## Accepted solution
```python
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a_rev = a[::-1]
        b_rev = b[::-1]
        if len(a_rev) > len(b_rev):
            b_rev += '0' * (len(a_rev) - len(b_rev))
        else:
            a_rev += '0' * (len(b_rev) - len(a_rev))
        
        temp = 0
        results = ''
        for i in range(len(a_rev)):
            digit = int(a_rev[i]) + int(b_rev[i]) + temp
            if digit == 2:
                temp = 1
                results += '0'
            elif digit == 3:
                temp = 1
                results += '1'
            else:
                temp = 0
                results += str(digit)
            if (i == len(a_rev)-1) & (temp != 0):
                results += '1'

        return results[::-1]
```

## Complexity
Pad to equal length, add right to left with a carry. Time O(n), space O(n), n = longer length.

## Notes
_To add._
