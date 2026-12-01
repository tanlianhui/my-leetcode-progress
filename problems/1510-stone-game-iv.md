# 1510. Stone Game IV

**Difficulty:** Hard · **Topics:** Math, Dynamic Programming, Minimax, Game Theory, Nim Game, Sprague–Grundy Theorem, Zero-Sum Game · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/stone-game-iv/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 29.4 MB | 33.9% | 2026-08-10 | 3 |
<!-- stats:end -->

## Summary
Players remove a square number of stones; can the first player win?

## Accepted solution
```python
from collections import defaultdict
alice_win_state = defaultdict(bool)
# dp[i] = True  如果存在任意平方數 s <= i，使得 dp[i - s] == False
# dp[i] = False 如果所有平方數 s <= i，dp[i - s] 都是 True
for i in range(1, 10**5):
    sq = 1
    while sq ** 2 <= i:
        if not alice_win_state[i - sq * sq]:
            alice_win_state[i] = True
            break
        sq += 1
# print(alice_win_state)

class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        return alice_win_state[n]
```

## Complexity
Game DP: a state wins if some square move leads to a losing state. Precomputed for all n: time O(N·√N), space O(N).

## Notes
_To add._
