# 2029. Stone Game IX

**Difficulty:** Medium · **Topics:** Array, Math, Greedy, Minimax, Counting, Game Theory, Nim Game, Zero-Sum Game · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/stone-game-ix/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 45 ms | 83.0% | 31.1 MB | 8.2% | 2026-08-18 | 5 |
<!-- stats:end -->

## Summary
Stone game where the running sum must avoid multiples of 3; does Alice win?

## Accepted solution
```python
class Solution:
    def stoneGameIX(self, stones: List[int]) -> bool:
        residual = [0]*3 
        for i in stones:
            residual[i%3] += 1

        print(residual)

        # Alice can only take residual 0
        if residual[1] == 0 and residual[2] == 0: return False 
        # sum is 1 means taking either residual of the three, Alice loses
        if residual[1] + residual[2] == 1: return False 
        # Alice can only take residual 0
        if residual[1] == 0: 
            if residual[2] < 3: return False
            return True if residual[0] % 2 == 1 else False  
        elif residual[2] == 0: 
            if residual[1] < 3: return False
            return True if residual[0] % 2 == 1 else False
        
        # 1,1,2,1,2,1,2...
        # 2,2,1,2,1,2,1...
        # let residual be [0, 2, 10] or [1, 2, 10]
        # Alice wins the 1st case by picking residual[1] first: 1,1,2,2
        # Alice wins the 2nd case by picking residual[2] first: 2,2,1,2,1,2,0,2
        if abs(residual[1] - residual[2]) > 2: return True
        
        # let residual be [0, 2, 3] or [1, 2, 3]
        # Alice wins the 1st case by picking residual[1] first: 1,1,2,2
        # Alice loses the 2nd case by either picking residual[1] first: 1,1,2,0,2 
        # or residual[2] frist: 2,2,1,2,1,0

        # let residual be [0, 2, 2] or [1, 2, 2]
        # Alice wins the 1st case by picking residual[1] first: 1,1,2,2
        # Alice loses the 2nd case by either picking residual[1] first: 1,1,2,0,2 
        # or residual[2] frist: 2,2,1,0,1
        return True if residual[0] % 2 == 0 else False
```

## Complexity
Count stones by value mod 3, then case analysis. Time O(n), space O(1). Leftover `print`.

## Notes
_To add._
