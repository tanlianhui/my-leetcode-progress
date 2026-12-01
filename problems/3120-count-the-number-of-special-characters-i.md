# 3120. Count the Number of Special Characters I

**Difficulty:** Easy · **Topics:** Hash Table, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-the-number-of-special-characters-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 24.9% | 19.1 MB | 71.5% | 2026-06-04 | 6 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        word_set = set(list(word))
        
        ct = 0
        for w in word_set:
            if w.lower() in word_set and w.upper() in word_set:
                ct += 1

        return ct // 2
```

## Complexity
_To add._

## Notes
_To add._
