# 168. Excel Sheet Column Title

**Difficulty:** Easy · **Topics:** Math, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/excel-sheet-column-title/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 90.1% | 2026-11-03 | 1 |
<!-- stats:end -->

## Summary
Convert a column number to its Excel title (1 → A, 28 → AB).

## Accepted solution
```python
class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        alphabet = "ZABCDEFGHIJKLMNOPQRSTUVWXY"
        title = ""
        while columnNumber:
            title += alphabet[columnNumber % 26]
            if columnNumber % 26 != 0: 
                columnNumber //= 26
            else: 
                columnNumber = columnNumber // 26 - 1
        return title[::-1]
```

## Complexity
Bijective base 26. Time O(log₂₆ n), space O(log₂₆ n).

## Notes
_To add._
