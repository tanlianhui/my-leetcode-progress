# 541. Reverse String II

**Difficulty:** Easy · **Topics:** Two Pointers, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reverse-string-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.4 MB | 26.8% | 2026-11-09 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        res = ""
        ct = 0
        for i in range(0, len(s), k):
            substr = s[i:i+k]
            res += substr if ct % 2 == 1 else substr[::-1]
            ct += 1
        return res
```

## Complexity
_To add._

## Notes
_To add._
