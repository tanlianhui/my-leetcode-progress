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
Does every `a` appear before every `b`?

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
Flag once a `b` is seen. Time O(n), space O(1).

## Notes
_To add._
