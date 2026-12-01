# 2904. Shortest and Lexicographically Smallest Beautiful String

**Difficulty:** Medium · **Topics:** String, Sliding Window · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/shortest-and-lexicographically-smallest-beautiful-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 7 ms | 18.1% | 19.2 MB | 79.4% | 2026-08-31 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        res = ""
        if s.count("1") < k: return ""
        for i in range(len(s)):
            for j in range(i+1, len(s)+1):
                if s[i:j].count("1") == k:
                    candidate = s[i:j]
                    if res == "" or len(candidate) < len(res) or (len(candidate) == len(res) and candidate < res):
                        res = candidate
                    break
        return res
```

## Complexity
_To add._

## Notes
_To add._
