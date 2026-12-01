# 13. Roman to Integer

**Difficulty:** Easy · **Topics:** Hash Table, Math, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/roman-to-integer/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 49 ms | 6.5% | 17.1 MB | 100.0% | 2024-01-17 | 1 |
<!-- stats:end -->

## Summary
Convert a Roman numeral to an integer.

## Accepted solution
```python
class Solution:
    def romanToInt(self, s: str) -> int:
        backward = s[::-1]
        correspondence = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
        total = 0
        for i in range(len(backward)):
            if (i > 0) & (correspondence[backward[i]] < correspondence[backward[i-1]]):
                total -= correspondence[backward[i]]
            else:
                total += correspondence[backward[i]]
        return total
```

## Complexity
Scan from the right; subtract a symbol when it is smaller than the one after it. Time O(n), space O(n) for the reversed copy.

## Notes
_To add._
