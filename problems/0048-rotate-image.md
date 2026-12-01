# 48. Rotate Image

**Difficulty:** Medium · **Topics:** Array, Math, Matrix · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/rotate-image/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 70.6% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
Rotate an n×n matrix 90° clockwise in place.

## Accepted solution
```python
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        for i in range(n):
            for j in range(i+1,n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
```

## Complexity
Transpose, then reverse each row. Time O(n²), space O(1).

## Notes
_To add._
