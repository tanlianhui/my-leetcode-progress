# 3532. Path Existence Queries in a Graph I

**Difficulty:** Medium · **Topics:** Array, Hash Table, Binary Search, Union-Find, Graph Theory · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/path-existence-queries-in-a-graph-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 85 ms | 76.8% | 49.3 MB | 92.3% | 2026-07-09 | 6 |
<!-- stats:end -->

## Summary
Can node a reach node b, where neighbours in sorted `nums` connect if they differ by ≤ maxDiff?

## Accepted solution
```python
class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        island = [0]*n
        for i in range(1, n):
            if abs(nums[i] - nums[i-1]) <= maxDiff:
                island[i] = island[i-1]
            else:
                island[i] = island[i-1] + 1

        return [island[a] == island[b] for a,b in queries]
```

## Complexity
Label consecutive "islands" in one pass, then compare labels per query. Time O(n + q), space O(n).

## Notes
_To add._
