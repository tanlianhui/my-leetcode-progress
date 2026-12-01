# 383. Ransom Note

**Difficulty:** Easy · **Topics:** Hash Table, Counting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/ransom-note/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 15 ms | 86.8% | 19.7 MB | 26.8% | 2026-11-04 | 3 |
<!-- stats:end -->

## Summary
Can `ransomNote` be built from the letters of `magazine`, using each letter once?

## First attempt (too slow)
```python
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_ls = list(magazine)
        for i in ransomNote:
            if i in magazine_ls: magazine_ls.remove(i)
            else:
                return False
        return True
```
`in` and `remove` on a list are both O(m), so O(n·m) in total.

## Solution 1: 26-letter count
```python
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine): return False
        ct = [0]*26
        for i in magazine:
            ct[ord(i) - ord("a")] += 1
        for i in ransomNote:
            if ct[ord(i) - ord("a")] == 0: return False
            else: ct[ord(i) - ord("a")] -= 1
        return True
```

## Solution 2: Counter one-liner
```python
from collections import Counter

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        return not Counter(ransomNote) - Counter(magazine)
```
Alternative (Python 3.10+): `Counter(ransomNote) <= Counter(magazine)`.

## Complexity
O(n + m) time, O(1) space (26 letters).

## Notes
- Count, don't search: position doesn't matter, only how many.
- Counter subtraction drops zero and negative counts, so an empty result means nothing is missing.
- Polish: compute the index once per character and hoist `ord("a")`.
