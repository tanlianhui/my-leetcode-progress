# 1886. Determine Whether Matrix Can Be Obtained By Rotation

**Difficulty:** Easy · **Topics:** Array, Matrix · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/determine-whether-matrix-can-be-obtained-by-rotation/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 7 ms | 1.6% | 19.5 MB | 14.2% | 2026-06-26 | 1 |
<!-- stats:end -->

## Summary
Can `mat` be rotated in 90° steps to equal `target`?

## Accepted solution
```python
class Solution:
    def findRotation(self, mat: List[List[int]], target: List[List[int]]) -> bool:
        n = len(mat)
        for rotate in range(4):
            new_mat= [[None]*n for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    print(i, j)
                    new_mat[j][n-1-i] = mat[i][j]
            if new_mat == target:
                return True
            mat = new_mat

        return False
```

## Complexity
Try up to four rotations. Time O(n²), space O(n²). Leftover `print` inside the double loop.

## Notes
_To add._
