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
Does a robot end at the origin after its moves?

## Accepted solution
```python
class Solution:
    def judgeCircle(self, moves: str) -> bool:
        if moves.count("U") == moves.count("D") and moves.count("L") == moves.count("R"):
            return True
        return False
```

## Complexity
Compare counts of U/D and L/R. Time O(n) (four passes), space O(1).

## Notes
_To add._
