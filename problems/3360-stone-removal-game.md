# 3360. Stone Removal Game

**Difficulty:** Easy · **Topics:** Math, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/stone-removal-game/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 41.8% | 2026-11-26 | 3 |
<!-- stats:end -->

## Summary
Players remove 10, 9, 8, … stones in turn; does Alice win?

## Accepted solution
```python
class Solution:
    def canAliceWin(self, n: int) -> bool:
        rm = 10
        win = False
        while n >= rm:
            n -= rm
            rm -= 1
            win = not win
        return win
```

## Complexity
Simulate until the next move is impossible. Time O(1) (at most 10 turns), space O(1).

## Notes
_To add._
