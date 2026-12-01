# 344. Reverse String

**Difficulty:** Easy · **Topics:** Two Pointers, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reverse-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 5 ms | 10.6% | 23.4 MB | 44.3% | 2026-11-04 | 1 |
<!-- stats:end -->

## Summary
Reverse a list of characters in place with O(1) extra memory.

## Solution
```python
class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        for i in range(len(s) // 2):
            s[i], s[len(s)-1-i] = s[len(s)-1-i], s[i]
```

## Complexity
Time O(n), space O(1).

## Notes
- Swap without a temp variable: `a, b = b, a` (right side evaluated first).
- `s = s[::-1]` only rebinds the local name; the caller's list is unchanged.
- `s[:] = s[::-1]` mutates but uses O(n) extra; `s.reverse()` is the built-in.
- `s[~i]` is the same as `s[-1-i]`.
- Explicit two-pointer form (`l`, `r`, `while l < r`) is the reusable pattern: LC125, LC167, LC11.
