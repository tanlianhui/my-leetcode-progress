# 3754. Concatenate Non-Zero Digits and Multiply by Sum I

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 11.1% | 19.3 MB | 30.9% | 2026-07-07 | 3 |
<!-- stats:end -->

## Summary
Concatenate n's non-zero digits into x and return x × (sum of those digits).

## Accepted solution
```python
class Solution:
    def sumAndMultiply(self, n: int) -> int:
        x = ""
        digit_ls = deque()
        for digit in str(n):
            if digit != "0":
                x += digit
                digit_ls.append(int(digit))
        return int(x) * sum(digit_ls) if x != "" else 0
```

## Complexity
Time O(d), space O(d).

## Notes
_To add._
