# 3558. Number of Ways to Assign Edge Weights I

**Difficulty:** Medium · **Topics:** Math, Tree, Depth-First Search · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/number-of-ways-to-assign-edge-weights-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 456 ms | 27.7% | 131.1 MB | 13.3% | 2026-06-11 | 2 |
<!-- stats:end -->

## Summary
Ways to assign weights 1/2 to edges so a deepest root-to-node path has odd total.

## Accepted solution
```python
class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        mp = dict()
        for edge in edges:
            if edge[0] not in mp:
                mp[edge[0]] = []
            if edge[1] not in mp:
                mp[edge[1]] = []
            mp[edge[0]].append(edge[1])
            mp[edge[1]].append(edge[0])
        
        def dfs(node, parent, depth):
            max_depth = depth
            # for each neighbor of node:
            for neighbor in mp[node]:
                if neighbor != parent:  # don't go back up
                    max_depth = max(dfs(neighbor, node, depth + 1), max_depth)
            return max_depth

        depth = dfs(node=1, parent=-1, depth=0)

        return 2**(depth-1) % (10**9 + 7)
```

## Complexity
DFS for max depth D; answer 2^(D−1). Time O(n), space O(n) (recursion + adjacency).

## Notes
_To add._
