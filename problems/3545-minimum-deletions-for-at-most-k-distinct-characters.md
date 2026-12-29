# 3545. Minimum Deletions for At Most K Distinct Characters

**Difficulty:** Easy · **Topics:** Hash Table, String, Greedy, Sorting, Counting · **Status:** ✅
**Link:** https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 63.41% | 19.38 MB | 19.54% | 2026-12-29 | — |
<!-- stats:end -->

## Summary
Delete as few characters as possible so the string has at most `k` distinct letters. Greedy: remove the rarest letters entirely.

## My attempts

### Attempt 1: 26-slot count + while loop (accepted, 3 ms, beats 34.17%)
```python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        ls = [0] * 26
        for c in s:
            ls[ord(c) - ord("a")] += 1
        ls = [i for i in ls if i != 0]
        ls.sort()

        total = 0
        while len(ls) > k:
            total += ls[0]
            ls = ls[1:]
        return total
```
What could be better: `ls = ls[1:]` copies the list every step (O(n) hidden in a loop). The loop isn't needed: after sorting, the deleted counts are one slice. Counting char by char in Python is slow; `Counter` does it in C.

### Attempt 2: `Counter` (accepted, 2 ms, beats 63.41%)
```python
from collections import Counter 
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        ls = [v for k,v in c.items() if v != 0]
        ls.sort()

        total = 0
        while len(ls) > k:
            total += ls[0]
            ls = ls[1:]
        return total
```
What could be better: `v != 0` never filters (Counter only stores present keys). Comprehension variable `k` reuses the parameter's name (harmless in Python 3's comprehension scope, but confusing); `.values()` is enough. While loop still there.

### Attempt 3: one slice, Wrong Answer (907 / 936)
```python
from collections import Counter 
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        return sum(sorted(c.values())[:len(c)-k])
```
What went wrong: when `len(c) < k`, `len(c) - k` is negative. `[:-2]` means "all but the last 2", not "nothing". `s = "uxyhf"`, `k = 7` returned 3, expected 0.

## Final solution
```python
from collections import Counter 
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        return sum(sorted(c.values(), reverse=True)[k:])
```

## Complexity
Time O(n) to count; sort is over ≤ 26 values. Space O(1) (≤ 26 keys).

## Notes
- Sorting descending and taking `[k:]` avoids the subtraction, so `k` larger than the list just gives an empty slice → 0.
- Negative slice bounds count from the end. Watch any `[:a - b]` that can go below 0 (or clamp with `max(0, ...)`).
- `Counter(s)` beats a manual `ord()` loop in Python because the counting runs in C.

## To do
