# 9. Palindrome Number

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/palindrome-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 43 ms | 5.0% | 17.4 MB | 100.0% | 2024-01-17 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if str(x) == str(x)[::-1]:
            return True
        else:
            return False
```

## Complexity
_To add._

## Notes
_To add._
