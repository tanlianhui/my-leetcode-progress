# 1967. Number of Strings That Appear as Substrings in Word

**Difficulty:** Easy · **Topics:** Array, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 7.9% | 19.3 MB | 30.6% | 2026-06-29 | 1 |
<!-- stats:end -->

## Summary
How many patterns appear as substrings of `word`?

## Accepted solution
```python
class Solution:
    def numOfStrings(self, patterns: List[str], word: str) -> int:
        ct = 0
        for pattern in patterns:
            if pattern in word:
                ct += 1

        return ct
```

## Complexity
`in` check per pattern. Time O(p · |word| · |pattern|) worst case, space O(1).

## Notes
_To add._
