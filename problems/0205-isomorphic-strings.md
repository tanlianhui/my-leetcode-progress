# 205. Isomorphic Strings

**Difficulty:** Easy · **Topics:** Hash Table, String · **Status:** ✅ Solved (two dicts and set one-liner)
**Link:** https://leetcode.com/problems/isomorphic-strings/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 96.3% | 19.1 MB | 76.8% | 2026-11-03 | 4 |
<!-- stats:end -->

## Summary
Can each character of `s` be replaced consistently (one-to-one) to get `t`?

## Final solution: mapping checked both ways
```python
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d = dict()
        for id, c in enumerate(s):
            if c not in d:
                d[c] = t[id]
            else:
                if d[c] != t[id]: return False
        d = dict()
        for id, c in enumerate(t):
            if c not in d:
                d[c] = s[id]
            else:
                if d[c] != s[id]: return False

        return True
```

## Failed attempt: one dict for both directions
```python
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d = dict()
        for a, b in zip(s, t):
            if a not in d or b not in d:
                d[a] = b
                d[b] = a
            elif not (d[a] == b and d[b] == a): return False
        return True
```
- `or` overwrites existing mappings when only one side is new: `"foo"/"bar"` returns True.
- One dict mixes the two alphabets: in `"aba"/"cac"`, `a` is both an `s` char and a `t` char, so its entries collide.

## Complexity
Time O(n), space O(alphabet).

## Notes
- `id` shadows a built-in; use `i`.
- `zip(s, t)` instead of `enumerate` + indexing.
- Two dicts (`s→t`, `t→s`) in one pass: new on both sides → record; both mapped and agreeing → continue; anything else → False.

## Solution 2: set one-liner
```python
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        return True if len(set(s)) == len(set(t)) == len(set(zip(s,t))) else False
```
- More pairs than distinct `s` chars → one `s` char maps to two `t` chars.
- More pairs than distinct `t` chars → two `s` chars map to one `t` char.
- Polish: drop `True if ... else False` and return the comparison itself.
- Elegant, but three passes and no early exit; the dict loop is the interview answer.
