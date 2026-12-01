# 392. Is Subsequence

**Difficulty:** Easy · **Topics:** Two Pointers, String, Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/is-subsequence/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 39.5% | 2026-06-16 | 3 |
<!-- stats:end -->

## Summary
Is `s` a subsequence of `t`?

## Accepted solution
```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s == "":
            return True
        if t == "":
            return False
        for letter in t:
            if s == "": break
            if letter == s[0]: s = s[1:]
        return s == ""
```

## Complexity
Walk `t`, consume `s` from the front. `s[1:]` copies each time, so time O(|t| + |s|²), space O(|s|). An index pointer would make it O(|t|).

## Notes
_To add._
