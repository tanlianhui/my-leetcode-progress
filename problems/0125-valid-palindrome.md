# 125. Valid Palindrome

**Difficulty:** Easy · **Topics:** Two Pointers, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/valid-palindrome/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 5 ms | 93.8% | 19.7 MB | 39.1% | 2026-09-10 | 4 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        ls = ""
        s = s.lower()
        for l in s:
            if l.isalnum(): ls += l
        return True if ls == ls[::-1] else False
```

## Complexity
_To add._

## Notes
_To add._
