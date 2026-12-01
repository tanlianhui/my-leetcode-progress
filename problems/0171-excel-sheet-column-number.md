# 171. Excel Sheet Column Number

**Difficulty:** Easy · **Topics:** Math, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/excel-sheet-column-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 26.8% | 2026-11-03 | 4 |
<!-- stats:end -->

## Summary
Convert an Excel column title (`"A"`, `"AB"`, `"ZY"`) to its column number.

## My attempts

### Attempt 1: reversed string with powers
```python
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        number = 0
        for power, a in enumerate(columnTitle[::-1]):
            number += (ord(a) - ord("A") + 1) * 26 ** power
        return number
```
Correct, but reverses the string and recomputes powers.

## Final solution: Horner's method
```python
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        number = 0
        a_ord = ord("A") - 1
        for a in columnTitle:
            number = number * 26 + ord(a) - a_ord
        return number
```

## Complexity
Time O(n), space O(1).

## Notes
- Horner: read left to right, shift (×26) then add the new digit, like reading `"472"` as 0 → 4 → 47 → 472.
- Bijective base 26: digits 1–26, no 0. That's why the `+1` offset exists.
- Related: LC168 (reverse direction), subtract 1 before each `% 26`.

## Claude's review
- `ch` and `offset` would be clearer names than `a` and `a_ord`.
