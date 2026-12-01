# 6. Zigzag Conversion

**Difficulty:** Medium · **Topics:** String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/zigzag-conversion/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 11 ms | 51.3% | 19.3 MB | 28.2% | 2026-09-14 | 3 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1: return s
        rows = [""] * numRows
        ct = 0
        direction = 1
        for i in s:
            rows[ct] += i
            ct += 1*direction
            if ct == numRows-1 or ct == 0:
                direction *= -1
        return ''.join(rows)
```

## Complexity
_To add._

## Notes
_To add._
