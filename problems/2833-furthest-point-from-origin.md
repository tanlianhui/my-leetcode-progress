# 2833. Furthest Point From Origin

**Difficulty:** Easy · **Topics:** String, Counting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/furthest-point-from-origin/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.4 MB | 7.0% | 2026-06-09 | 2 |
<!-- stats:end -->

## Summary
Furthest distance from the origin when `_` can be L or R.

## Accepted solution
```python
class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        move_list = list(moves)
        r_counts = move_list.count("R")
        l_counts = move_list.count("L")
        space_counts = move_list.count("_")

        return abs(r_counts - l_counts) + space_counts
```

## Complexity
|R − L| + count of `_`. Time O(n), space O(n) for the list copy.

## Notes
_To add._
