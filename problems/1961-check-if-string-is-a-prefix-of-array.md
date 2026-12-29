# 1961. Check If String Is a Prefix of Array

**Difficulty:** Easy · **Topics:** Array, Two Pointers, String · **Status:** ✅
**Link:** https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.24 MB | 28.62% | 2026-12-29 | — |
<!-- stats:end -->

## Summary
Is `s` exactly the concatenation of the first k words (in order, no reordering or skipping) for some k ≥ 1? `s` must end on a word boundary.

## My attempts

### Hint confusion
LeetCode's hint "create all combinations" means the k prefix concatenations `w0`, `w0+w1`, … (only `len(words)` candidates), not reorderings.

### Attempt 1: consume `s` by slicing (accepted, 1 ms, beats 22.40%)
```python
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        for w in words:
            if s == "": return True
            if w == s[:len(w)]:
                s = s[len(w):]
            else:
                return False
        return False if s else True
```
Correct (handles word boundary and words longer than what's left). But `s = s[len(w):]` copies the rest of `s` every word: up to O(|s|²). `False if s else True` is `not s`.

### Attempt 2: `startswith` with caller/argument swapped
```python
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        for w in words:
            if s == "": return True
            if w.startswith(s[:len(w)], idx):
                idx += len(w)
                continue
            else:
                return False
        return not s # if s has leftover, not a prefix array --> False
```
What went wrong: `w.startswith(..., idx)` reads `w` from `idx`; needed `s.startswith(w, idx)`. Also `s` no longer shrinks, so `s == ""` / `not s` never fire; the end check must use `idx == len(s)`. `s = "ab"`, `words = ["a", "b"]` returned False.

### Attempt 3: missing final return
```python
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        for w in words:
            if s.startswith(w, idx):
                idx += len(w)
            else:
                return False
            if idx == len(s): return True
```
What went wrong: if every word matches but `s` has leftovers (`s = "abc"`, `words = ["a", "b"]`), the loop ends and the function returns `None`, not `False`.

## Final solution
```python
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        for w in words:
            if s.startswith(w, idx):
                idx += len(w)
            else:
                return False
            if idx == len(s): return True
        return False # leftovers
```

## Complexity
Time O(|s|) (each character compared at most once), space O(1).

## Notes
- `x.startswith(y, i)` = "does `x`, read from `i`, begin with `y`?" Match without slicing.
- Index pointer instead of shrinking the string avoids O(n) copies in a loop.
- Every path of a `-> bool` function needs an explicit return; falling off the end gives `None`.

## To do
