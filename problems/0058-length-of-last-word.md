# 58. Length of Last Word

**Difficulty:** Easy · **Topics:** String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/length-of-last-word/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 34 ms | 0.3% | 17.4 MB | 100.0% | 2024-01-17 | 1 |
<!-- stats:end -->

## Summary
Length of the last word in a string.

## Accepted solution
```python
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        return len(s.strip(' ').split(' ')[-1])
```

## Complexity
Time O(n), space O(n) from `split`.

## Notes
_To add._
