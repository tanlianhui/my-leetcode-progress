# 1260. Shift 2D Grid

**Difficulty:** Easy · **Topics:** Array, Matrix, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/shift-2d-grid/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.6 MB | 25.2% | 2026-07-20 | 2 |
<!-- stats:end -->

## Summary
Shift every element of a 2D grid forward k times.

## Accepted solution
```python
class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        flatten_grid = []
        for i in grid:
            flatten_grid += i
        k = k % len(flatten_grid)
        reordered_flatten_grid = flatten_grid[-k:] + flatten_grid[:-k]
        
        reordered_grid = []
        for i in range(0, m*n, n):
            reordered_grid.append(reordered_flatten_grid[i:i+n])

        return reordered_grid
```

## Complexity
Flatten, rotate by `k % (m·n)`, re-split. Time O(m·n), space O(m·n).

## Notes
_To add._
