# 2685. Count the Number of Complete Components

**Difficulty:** Medium · **Topics:** Depth-First Search, Breadth-First Search, Union-Find, Graph Theory · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-the-number-of-complete-components/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 56 ms | 31.4% | 21.1 MB | 17.2% | 2026-07-13 | 2 |
<!-- stats:end -->

## Summary
Count connected components that are complete graphs.

## Accepted solution
```python
class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = [-1] * n  # visited[i] = 所屬 component 編號，-1 表示未訪問
        comp_id = 0

        from collections import defaultdict
        adj = defaultdict(list)
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        def dfs(node, comp_id):
            visited[node] = comp_id
            for neighbor in adj[node]:
                if visited[neighbor] == -1:
                    dfs(neighbor, comp_id)

        for node in range(n):
            if visited[node] == -1:  # 還沒歸類
                # 從這個 node 開始 DFS，把所有能到達的節點標記成 comp_id
                dfs(node, comp_id)
                comp_id += 1

        node_count = defaultdict(int)
        edge_count = defaultdict(int)
        for node in range(n):
            node_count[visited[node]] += 1
        for n1, n2 in edges:
            edge_count[visited[n1]] += 1

        ct = 0
        for component_id in range(max(visited) + 1):
            # 算出每個 component 有幾個節點、幾條 edge
            if edge_count[component_id] == node_count[component_id]* (node_count[component_id] - 1) / 2:
                ct += 1

        return ct
```

## Complexity
DFS labels components; a component is complete when edges = v(v−1)/2. Time O(n + e), space O(n + e).

## Notes
_To add._
