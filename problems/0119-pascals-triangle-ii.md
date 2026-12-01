# 119. Pascal's Triangle II

**Difficulty:** Easy · **Topics:** Array, Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/pascals-triangle-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 36.4% | 2026-06-16 | 4 |
<!-- stats:end -->

## Summary
Return row `rowIndex` of Pascal's triangle.

## Accepted solution
```python
class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        row = [1]
        for i in range(rowIndex+1):
            newRow = [1] * (i+1)
            for j in range(1,i):
                newRow[j] = row[j-1] + row[j]
            row = newRow
        return row
```

## Complexity
Time O(k²), space O(k).

## Notes
_To add._
