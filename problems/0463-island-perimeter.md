# 463. Island Perimeter

**Difficulty:** Easy · **Topics:** Array, Matrix · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/island-perimeter/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 29 ms | 83.1% | 19.5 MB | 73.0% | 2026-11-05 | 2 |
<!-- stats:end -->

## Summary
Grid of land (1) and water (0) with exactly one island. Return its perimeter.

## Attempt 1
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

Bug: `for j in grid[i]` looped over cell **values** (0/1), not column indices.

## Final solution
```python
class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        all_sides = sum(sum(i) for i in grid) * 4
        neighbors = 0
        # across rows
        for i in range(len(grid)-1):
            for j in range(len(grid[i])):
                if grid[i][j] and grid[i+1][j]:
                    neighbors += 1
        # across columns
        for row in grid:
            for j in range(len(row)-1):
                if row[j] and row[j+1]:
                    neighbors += 1
        return all_sides - neighbors * 2
```
Small nit left: the comments are swapped (the first loop counts vertical pairs).

## Approach
4 sides per land cell, minus 2 for every pair of touching land cells. O(rows × cols), no DFS needed.
