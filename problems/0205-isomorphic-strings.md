# 205. Isomorphic Strings

**Difficulty:** Easy · **Topics:** Hash Table, String · **Status:** ✅ Solved · 🟡 set one-liner not written yet
**Link:** https://leetcode.com/problems/isomorphic-strings/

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

## To do: set one-liner
Compare the sizes of `set(s)`, `set(t)` and `set(zip(s, t))`. How must the three relate for a one-to-one mapping? Write it as one chained comparison.
