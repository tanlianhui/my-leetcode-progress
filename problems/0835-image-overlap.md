# 835. Image Overlap

**Difficulty:** Medium · **Topics:** Array, Matrix · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/image-overlap/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 179 ms | 83.0% | 19.7 MB | 39.5% | 2026-09-14 | 3 |
<!-- stats:end -->

## Summary
Largest overlap of 1s between two binary images under translation.

## Accepted solution
```python
from collections import defaultdict
class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        n = len(img1)
        shape1, shape2 = [], []
        for i in range(n):
            for j in range(n):
                if img1[i][j] == 1:
                    shape1.append((i,j))
                if img2[i][j] == 1:
                    shape2.append((i,j))
        
        freq = defaultdict(int)
        for x1, y1 in shape1:
            for x2, y2 in shape2:
                freq[(x1-x2, y1-y2)] += 1
        return max(freq.values()) if freq else 0
```

## Complexity
Count every (shift) between pairs of 1-cells. Time O(a·b) where a, b are the counts of 1s (O(n⁴) worst), space O(n²) shifts.

## Notes
_To add._
