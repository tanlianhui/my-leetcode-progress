# 877. Stone Game

**Difficulty:** Medium · **Topics:** Array, Math, Dynamic Programming, Minimax, Game Theory, Zero-Sum Game · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/stone-game/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 58.3% | 2026-08-03 | 1 |
<!-- stats:end -->

## Summary
Two players take piles from either end; does the first player win?

## Accepted solution
```python
class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        # Alice 在遊戲開始前就能看出奇數位總和 vs. 偶數位總和哪個大，然後選擇永遠只拿那一組。
        # 拿第一個 -> 永遠拿奇數位；拿最後一個 -> 永遠拿偶數位
        return True
```

## Complexity
Always true: with an even number of piles, the first player can take all even- or all odd-indexed piles. Time O(1), space O(1).

## Notes
_To add._
