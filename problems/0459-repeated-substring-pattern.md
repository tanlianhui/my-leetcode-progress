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
Can the string be built by repeating one of its substrings?

## Accepted solution
```python
class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        return True if s in (s+s)[1:-1] else False
```

## Complexity
Look for `s` inside `(s+s)[1:-1]`. Time O(n) on average for the search (worst case O(n²)), space O(n).

## Notes
_To add._
