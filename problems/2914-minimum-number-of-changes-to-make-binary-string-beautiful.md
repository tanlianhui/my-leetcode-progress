# 2914. Minimum Number of Changes to Make Binary String Beautiful

**Difficulty:** Medium · **Topics:** String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 19 ms | 44.1% | 19.6 MB | 69.4% | 2026-11-18 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def minChanges(self, s: str) -> int:
        ct = 0
        for i in range(0, len(s), 2):
            if i < len(s) and s[i] != s[i+1]: ct += 1
        return ct
```

## Complexity
_To add._

## Notes
_To add._
