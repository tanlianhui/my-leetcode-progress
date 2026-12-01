# 118. Pascal's Triangle

**Difficulty:** Easy · **Topics:** Array, Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/pascals-triangle/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 70.8% | 2026-06-16 | 1 |
<!-- stats:end -->

## Summary
Build the first `numRows` rows of Pascal's triangle.

## Accepted solution
```python
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        if numRows==1: return [[1]]
        res = [[1], [1,1]]
        for _ in range(numRows-2):
            row = [1]
            for pair in range(len(res[-1])-1):
                row.append(res[-1][pair] + res[-1][pair+1])
            row.append(1)
            res.append(row)
        return res
```

## Complexity
Time O(numRows²), space O(numRows²) for the output.

## Notes
_To add._
