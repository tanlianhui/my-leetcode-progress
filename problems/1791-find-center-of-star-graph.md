# 1791. Find Center of Star Graph

**Difficulty:** Easy · **Topics:** Graph Theory · **Status:** ✅
**Link:** https://leetcode.com/problems/find-center-of-star-graph/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 43.33 MB | 37.68% | 2026-12-31 | — |
<!-- stats:end -->

## Summary
A star graph has one center connected to every other node. Given its edges, return the center.

## My attempts
Accepted on the first try.

## Final solution
```python
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first_edge, second_edge = edges[0], edges[1]
        return first_edge[0] if first_edge[0] in second_edge else first_edge[1]
```

## Complexity
Time O(1), space O(1).

## Notes
- The center is in every edge, so it's the node shared by any two edges; no need to read the rest or count degrees.
- Memory figure is almost all the input list; the "beats" % can't really move.
- Optional style: `(a, b), (c, d) = edges[0], edges[1]` then `a if a in (c, d) else b`.

## To do
