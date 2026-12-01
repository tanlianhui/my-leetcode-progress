# 2063. Vowels of All Substrings

**Difficulty:** Medium · **Topics:** Math, String, Dynamic Programming, Combinatorics · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/vowels-of-all-substrings/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 119 ms | 5.0% | 18.4 MB | 100.0% | 2024-01-18 | 4 |
<!-- stats:end -->

## Summary
Total number of vowels across all substrings.

## Accepted solution
```python
class Solution:
    def countVowels(self, word: str) -> int:
        ct = 0
        for i in range(len(word)):
            if word[i] in ['a','e','i','o','u']:
                ct += (len(word)-i)*(i+1)
        return ct
```

## Complexity
Each vowel at i appears in `(i+1)·(n−i)` substrings. Time O(n), space O(1).

## Notes
_To add._
