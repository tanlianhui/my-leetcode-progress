# 3838. Weighted Word Mapping

**Difficulty:** Easy · **Topics:** Array, String, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/weighted-word-mapping/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 99.6% | 19.4 MB | 15.1% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        alphabets = 'abcdefghijklmnopqrstuvwxyz'
        alphabet_to_weight = {alphabets[i]:weights[i] for i in range(26)}

        result = ""
        for word in words:
            word_weight = 0
            for letter in word:
                word_weight += alphabet_to_weight[letter]
            result += alphabets[25 - word_weight%26]
    
        return result
```

## Complexity
_To add._

## Notes
_To add._
