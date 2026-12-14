# 1844. Replace All Digits with Characters

**Difficulty:** Easy · **Topics:** String · **Status:** ✅
**Link:** https://leetcode.com/problems/replace-all-digits-with-characters/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.13 MB | 61.95% | 2026-12-14 | — |
<!-- stats:end -->

## Summary
Even indices hold letters, odd indices hold digits. Replace each digit `d` at index `i` with the letter `d` places after `s[i-1]`.

## My attempts

### Attempt 1: string concatenation (accepted)
```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        for i in range(0, len(s), 2):
            res += s[i]
            if i+1 < len(s):
                res += chr(ord(s[i]) + int(s[i+1]))
        return res
```
What could be better: `res += ...` on an immutable string is O(n²) in theory (CPython often optimises it). The bounds check runs every step but only matters for odd length.

### Attempt 2: list + join
```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        for i in range(1, len(s), 2):
            res.append(s[i-1])
            res.append(chr(ord(s[i-1]) + int(s[i])))
        if s[-1].isalpha(): res.append(s[-1])
        return "".join(res)
```
Correct. `len(s) % 2` would state the reason for the tail case more directly than `isalpha()`.

## Final solution
```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(res), 2):
            res[i] = chr(ord(res[i-1]) + int(s[i]))
        return "".join(res)
```

## Complexity
Time O(n), space O(n) for the list.

## Notes
- Build strings with a list + `"".join`, not `+=` in a loop.
- Overwriting a mutable copy removes the odd-length tail case: letters are already in place.
- Nit: read letter and digit from the same source (`s[i-1]`, `s[i]`) for clarity.

## To do
