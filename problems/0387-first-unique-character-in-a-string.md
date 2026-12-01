# 387. First Unique Character in a String

**Difficulty:** Easy · **Topics:** Hash Table, String, Counting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/first-unique-character-in-a-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.6 MB | 60.8% | 2026-11-04 | 3 |
<!-- stats:end -->

## Summary
Return the index of the first character that appears only once, or -1.

## Solution 1: count, then scan
```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = dict()
        for c in s:
            if c not in d: d[c] = 1
            else: d[c] += 1
        for i in range(len(s)):
            if d[s[i]] == 1: return i
        return -1
```

## Solution 2: loop over 26 letters with `find` / `rfind`
```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        first_id = 10**5+1
        for c in "abcdefghijklmnopqrstuvwxyz":
            if s.find(c) == s.rfind(c) and s.find(c) != -1:
                first_id = min(first_id, s.find(c))
        return first_id if first_id != 10**5+1 else -1
```
Usually faster in Python: `find`/`rfind` scan in C.

## Notes
- Counting idioms: `d.get(c, 0) + 1`, `defaultdict(int)`, `Counter(s)`.
- `enumerate` instead of `range(len(s))` + `s[i]`.
- Short-circuit `and`: Python skips the right side when the left is False, so put the cheap or filtering check first: `idx = s.find(c)` then `if idx != -1 and idx == s.rfind(c)`.
- Use `len(s)` or `float('inf')` instead of the magic number `10**5+1`.
- `string.ascii_lowercase` is the alphabet string.
