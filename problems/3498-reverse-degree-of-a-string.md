# 3498. Reverse Degree of a String

**Difficulty:** Easy · **Topics:** String, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reverse-degree-of-a-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 7 ms | 77.8% | 19.3 MB | 8.7% | 2026-10-04 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def reverseDegree(self, s: str) -> int:
        total = 0
        for c in range(len(s)):
            total += (ord("z")-ord(s[c])+1)*(c+1)
        return total
```

## Complexity
_To add._

## Notes
_To add._
