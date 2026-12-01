# 292. Nim Game

**Difficulty:** Easy · **Topics:** Math, Brainteaser, Minimax, Game Theory, Nim Game, Impartial Game · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/nim-game/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 57.2% | 2026-11-03 | 4 |
<!-- stats:end -->

## Summary
Nim with 1–3 stones per turn: can the first player win?

## Accepted solution
```python
class Solution:
    def canWinNim(self, n: int) -> bool:
        return bool(n % 4)
```

## Complexity
Lose exactly when `n % 4 == 0`. Time O(1), space O(1).

## Notes
_To add._
