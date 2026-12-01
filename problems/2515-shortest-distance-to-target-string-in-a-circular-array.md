# 2515. Shortest Distance to Target String in a Circular Array

**Difficulty:** Easy · **Topics:** Array, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/shortest-distance-to-target-string-in-a-circular-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 24.8% | 2026-06-09 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def closestTarget(self, words: List[str], target: str, startIndex: int) -> int:
        if target not in words:
            return -1
        circular_words = words * 3
        start = startIndex + len(words)
        for i in range(len(words)):
            if circular_words[start + i] == target or circular_words[start - i] == target:
                return i
```

## Complexity
_To add._

## Notes
_To add._
