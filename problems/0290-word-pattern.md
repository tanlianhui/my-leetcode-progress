# 290. Word Pattern

**Difficulty:** Easy · **Topics:** Hash Table, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/word-pattern/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 39.8% | 2026-11-04 | 3 |
<!-- stats:end -->

## Summary
Does a string of words follow a letter pattern one-to-one?

## Accepted solution
```python
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        p_ls = list(pattern)
        s_ls = s.split()
        if len(p_ls) != len(s_ls): return False
        d1, d2 = dict(), dict()
        for a, b in zip(p_ls, s_ls):
            if a not in d1: d1[a] = b
            if b not in d2: d2[b] = a
            if d1[a] != b or d2[b] != a: return False
        return True
```

## Complexity
Two dicts (letter → word, word → letter). Time O(n), space O(n).

## Notes
_To add._
