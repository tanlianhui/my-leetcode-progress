# 20. Valid Parentheses

**Difficulty:** Easy · **Topics:** String, Stack, Bracket Sequences · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/valid-parentheses/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 29 ms | 3.3% | 17.5 MB | 100.0% | 2024-01-17 | 9 |
<!-- stats:end -->

## Summary
Check that brackets `()[]{}` are balanced and correctly nested.

## Accepted solution
```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        corr = {'(':')', '[':']', '{':'}'}

        for i in s:
            if i in ['(','[','{']:
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                elif i == corr[stack[-1]]:
                    stack.pop(-1)   
                else:
                    return False
            
        if len(stack) == 0: ## OR: return len(stack)==0
            return True
        else:
            return False
```

## Complexity
Stack. Time O(n), space O(n).

## Notes
_To add._
