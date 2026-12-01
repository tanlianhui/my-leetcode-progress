# 796. Rotate String

**Difficulty:** Easy · **Topics:** String, String Matching · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/rotate-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 31.2% | 2026-06-09 | 1 |
<!-- stats:end -->

## Summary
Can `s` become `goal` by rotating it?

## Accepted solution
```python
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        for _ in range(len(s)):
            if s == goal:
                return True
            s = s[1:] + s[0]
        return False
```

## Complexity
Try every rotation. Time O(n²), space O(n).

## Notes
_To add._
