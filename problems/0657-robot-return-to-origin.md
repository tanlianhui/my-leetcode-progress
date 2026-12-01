# 657. Robot Return to Origin

**Difficulty:** Easy · **Topics:** String, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/robot-return-to-origin/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 62.2% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def judgeCircle(self, moves: str) -> bool:
        if moves.count("U") == moves.count("D") and moves.count("L") == moves.count("R"):
            return True
        return False
```

## Complexity
_To add._

## Notes
_To add._
