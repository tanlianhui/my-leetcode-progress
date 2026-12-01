# 1614. Maximum Nesting Depth of the Parentheses

**Difficulty:** Easy · **Topics:** String, Stack, Bracket Sequences · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 66.7% | 2026-10-04 | 1 |
<!-- stats:end -->

## Summary
Maximum nesting depth of a valid parentheses string.

## Accepted solution
```python
class Solution:
    def maxDepth(self, s: str) -> int:
        level, max_lv = 0, 0
        for i in s:
            if i == '(':
                level += 1
            elif i == ')':
                level -= 1
            max_lv = max(max_lv, level)
            
        return max_lv
```

## Complexity
Running depth counter. Time O(n), space O(1).

## Notes
_To add._
