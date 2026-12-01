# 2124. Check if All A's Appears Before All B's

**Difficulty:** Easy · **Topics:** String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 19.1% | 2026-11-23 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def checkString(self, s: str) -> bool:
        b_appears = False
        for ch in s:
            if ch == "b": b_appears = True 
            if b_appears and ch == "a": return False
        return True
```

## Complexity
_To add._

## Notes
_To add._
