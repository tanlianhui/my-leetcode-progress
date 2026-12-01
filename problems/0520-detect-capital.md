# 520. Detect Capital

**Difficulty:** Easy · **Topics:** String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/detect-capital/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 14.5% | 2026-11-09 | 1 |
<!-- stats:end -->

## Summary
Is a word's capitalisation valid (all caps, all lower, or only the first letter capital)?

## Accepted solution
```python
class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        if word.upper() == word: return True
        if word[1:].lower() == word[1:]: return True
        return False
```

## Complexity
Time O(n), space O(n) for the case-converted copies.

## Notes
_To add._
