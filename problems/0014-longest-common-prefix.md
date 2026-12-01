# 14. Longest Common Prefix

**Difficulty:** Easy · **Topics:** Array, String, Trie · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/longest-common-prefix/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 42 ms | 2.6% | 17.3 MB | 100.0% | 2024-01-17 | 6 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = str()
        strs.sort()
        for i in range(len(strs[0])):
            if strs[0][i] == strs[-1][i]:
                prefix += strs[0][i]
            else:
                break
        return prefix
```

## Complexity
_To add._

## Notes
_To add._
