# 3612. Process String with Special Operations I

**Difficulty:** Medium · **Topics:** String, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/process-string-with-special-operations-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 4 ms | 71.1% | 23.3 MB | 73.0% | 2026-06-16 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def processStr(self, s: str) -> str:
        result = ""
        for letter in s:
            if letter.isalpha():
                result += letter
            elif letter == "#":
                result += result
            elif letter == "%":
                result = result[::-1]
            elif letter == "*":
                result = result[:-1]
        return result
```

## Complexity
_To add._

## Notes
_To add._
