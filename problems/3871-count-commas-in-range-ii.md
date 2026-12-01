# 3871. Count Commas in Range II

**Difficulty:** Medium · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-commas-in-range-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 38.8% | 2026-09-09 | 6 |
<!-- stats:end -->

## Summary
Same as 3870 for very large n.

## Accepted solution
```python
class Solution:
    def countCommas(self, n: int) -> int:
        # 關鍵洞察：換個角度數，從「每個數有幾個逗號」改成「每個逗號位置影響幾個數」。
        # 一個數的逗號數等於它跨過幾個門檻（1,000 / 1,000,000 / ...）：

        # 1,234          → >= 1,000          → 1 個逗號
        # 1,234,567      → >= 1,000 且 >= 1,000,000   → 2 個逗號

        # 所以：
        c = 0
        p = 1000
        while p<=n:
            c+=n-p+1
            p*=1000
        return c
```

## Complexity
Each power of 1000 adds one comma to all numbers above it. Time O(log₁₀₀₀ n), space O(1).

## Notes
_To add._
