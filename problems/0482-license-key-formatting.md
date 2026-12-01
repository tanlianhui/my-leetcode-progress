# 482. License Key Formatting

**Difficulty:** Easy · **Topics:** String · **Status:** ✅ Solved (reverse and `join` versions)
**Link:** https://leetcode.com/problems/license-key-formatting/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 95.6% | 19.7 MB | 59.3% | 2026-11-05 | 3 |
<!-- stats:end -->

## Summary
Remove dashes, uppercase, and regroup into blocks of `k` from the right. The first group may be shorter.

## Solution 1: build reversed
```python
class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        s = s.replace("-", "")
        res = ""
        for i, c in enumerate(s[::-1]):
            res += c.upper() + "-" if i % k == k-1 else c.upper()
        res = res.rstrip("-")
        return res[::-1]
```

## Attempts with `"-".join`
1. Hardcoded `"-"` after the first group gave `"A-"` for `s = "a", k = 2`.
2. Latest version dropped the short first group entirely:
```python
class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        s = s.replace("-", "").upper()
        n = len(s)
        first = n%k
        return "-".join(s[i:i+k] for i in range(first, n, k))
```
`"2-5g-3-J"`, k=2 returns `"5G-3J"`, expected `"2-5G-3J"`.

## Solution 2: groups + `"-".join`
```python
class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        s = s.replace("-", "").upper()
        n = len(s)
        # leading n%k characters
        first = n%k
        groups = [s[:first]] if first else []
        groups += [s[i:i+k] for i in range(first, n, k)]
        return "-".join(groups)
```
Starting with `[""]` when `first == 0` would add a leading dash, hence the conditional.

Tests: `"5F3Z-2e-9-w"`/4 → `"5F3Z-2E9W"`, `"2-5g-3-J"`/2 → `"2-5G-3J"`, `"---"`/3 → `""`, `"a"`/2 → `"A"`.

## Notes
- Uppercase the whole string once.
- `join` puts separators only between items, so no stripping needed.
- Long one-liners hide bugs. Two or three short lines are easier to trace.
