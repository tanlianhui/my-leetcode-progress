# 836. Rectangle Overlap

**Difficulty:** Easy · **Topics:** Math, Geometry · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/rectangle-overlap/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 41.0% | 2026-09-14 | 2 |
<!-- stats:end -->

## Summary
Do two axis-aligned rectangles overlap with positive area?

## Accepted solution
```python
class Solution:
    def isRectangleOverlap(self, rec1: List[int], rec2: List[int]) -> bool:
        x11,y11,x12,y12 = rec1
        x21,y21,x22,y22 = rec2
        if x11 >= x22 or y11 >= y22 or x21 >= x12 or y21 >= y12:
            return False
        return True
```

## Complexity
Check the four separating conditions. Time O(1), space O(1).

## Notes
_To add._
