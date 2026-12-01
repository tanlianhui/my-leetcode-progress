# 242. Valid Anagram

**Difficulty:** Easy · **Topics:** Hash Table, String, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/valid-anagram/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 10 ms | 80.6% | 19.2 MB | 97.4% | 2026-11-03 | 2 |
<!-- stats:end -->

## Summary
Are two strings anagrams of each other?

## Accepted solution
```python
from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        d1, d2 = defaultdict(int), defaultdict(int)
        for a, b in zip(s, t):
            d1[a] += 1
            d2[b] += 1
        return d1 == d2
```

## Complexity
Two character counters compared. Time O(n), space O(1) (bounded alphabet).

## Notes
_To add._
