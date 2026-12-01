# 3121. Count the Number of Special Characters II

**Difficulty:** Medium · **Topics:** Hash Table, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-the-number-of-special-characters-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 283 ms | 44.6% | 28.4 MB | 6.4% | 2026-06-04 | 1 |
<!-- stats:end -->

## Summary
Count letters whose every lowercase occurrence comes before the first uppercase one.

## Accepted solution
```python
class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        word_dict = dict()
        for i in range(len(word)):
            letter = word[i]
            if letter in word_dict:
                word_dict[letter].append(i)
            else:
                word_dict[letter] = [i]

        ct = 0
        for k in word_dict.keys():
            if k == k.lower():
                if k.upper() in word_dict:
                    if min(word_dict[k.upper()]) > max(word_dict[k]):
                        ct += 1

        return ct
```

## Complexity
Store index lists per character, compare max lowercase with min uppercase. Time O(n), space O(n).

## Notes
_To add._
