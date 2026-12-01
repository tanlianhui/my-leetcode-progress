# 3643. Flip Square Submatrix Vertically

**Difficulty:** Easy · **Topics:** Array, Two Pointers, Matrix · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/flip-square-submatrix-vertically/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 9 ms | 3.8% | 19.5 MB | 11.2% | 2026-06-16 | 1 |
<!-- stats:end -->

## Summary
Flip a k×k square inside a grid upside down.

## Accepted solution
```python
class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        new_grid = []
        for i in range(len(grid)):
            new_row = []
            for j in range(len(grid[i])):
                if x+k-1 >= i and i >= x and y+k-1 >= j and j >= y:
                    new_row.append(grid[2*x + k - 1-i][j])
                else:
                    new_row.append(grid[i][j])
            new_grid.append(new_row)
        return new_grid
```

## Complexity
Build a new grid, mapping row i to its mirror within the square. Time O(m·n), space O(m·n).

## Notes
_To add._
