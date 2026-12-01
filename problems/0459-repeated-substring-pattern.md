# 459. Repeated Substring Pattern

**Difficulty:** Easy · **Topics:** String, String Matching, Z Algorithm, Knuth–Morris–Pratt Algorithm · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/repeated-substring-pattern/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 61.4% | 19.3 MB | 43.5% | 2026-09-02 | 6 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        return True if s in (s+s)[1:-1] else False
```

## Complexity
_To add._

## Notes
_To add._
