# 463. Island Perimeter

**Difficulty:** Easy · **Topics:** Array, Matrix · **Status:** 🟡 Unfinished (one loop bug)
**Link:** https://leetcode.com/problems/island-perimeter/

## Summary
Grid of land (1) and water (0) with exactly one island. Return its perimeter.

## Latest attempt
```python
class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        all_sides = sum(sum(i) for i in grid) * 4
        print(all_sides)
        neighbors = 0
        # across rows
        for i in range(len(grid)-1):
            for j in grid[i]:
                if grid[i][j] and grid[i+1][j]:
                    neighbors += 1
        print(neighbors)
        # across columns
        for i in grid:
            for j in range(len(i)-1):
                if i[j] + i[j+1] == 2:
                    neighbors += 1
        print(neighbors)
        return all_sides - neighbors * 2
```
Example 1 returns 12, expected 16. `[[1],[1]]` raises `IndexError`.

## To do
- `for j in grid[i]` loops over cell **values** (0/1), not column indices. The second loop already does it right.
- Remove the `print`s; swap the comments (first loop is vertical pairs); use `for row in grid:`; pick one style for "both are land".

## Approach
4 sides per land cell, minus 2 for every pair of touching land cells. O(rows × cols), no DFS needed.
