# 5. Longest Palindromic Substring

**Difficulty:** Medium · **Topics:** Two Pointers, String, Dynamic Programming, Manacher · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/longest-palindromic-substring/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 529 ms | 30.7% | 19.3 MB | 22.9% | 2026-09-02 | 7 |
<!-- stats:end -->

## Summary
Longest palindromic substring.

## Accepted solution
```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        if len(s) <= 1: return s
        
        for c in range(len(s)):
            # center
            l, r = c, c
            ct = 1
            res = max(res, s[c], key=len)
            while ct <= len(s) and l>=1 and r+1<len(s):
                if s[l-1] == s[r+1]:
                    res = res if len(res) > r-l+1+2 else s[l-1:r+1+1]
                    l, r = l-1, r+1
                    ct += 2
                else:
                    break

        for c in range(len(s) - 1):
            if s[c] == s[c+1]:
                l, r = c, c+1
                ct = 2
                res = max(res, s[c:c+2], key=len)
                # center pair
                while ct <= len(s) and l>=1 and r+1<len(s):
                    if s[l-1] == s[r+1]:
                        res = res if len(res) > r-l+1+2 else s[l-1:r+1+1]
                        l, r = l-1, r+1
                        ct += 2
                    else:
                        break
                    
        return res
```

## Complexity
Expand around every centre (odd and even). Time O(n²), space O(n) for the result string.

## Notes
_To add._
