# 28. Find the Index of the First Occurrence in a String

**Difficulty:** Easy · **Topics:** Two Pointers, String, String Matching, Z Algorithm, Knuth–Morris–Pratt Algorithm, Boyer–Moore String-Search Algorithm · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 36 ms | 5.0% | 17.4 MB | 100.0% | 2024-01-17 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(haystack)):
            print(haystack)
            if haystack[i:i+len(needle)] == needle:
                return i

        return -1
```

## Complexity
_To add._

## Notes
_To add._
