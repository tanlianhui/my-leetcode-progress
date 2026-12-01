# 3870. Count Commas in Range

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-commas-in-range/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 31.7% | 2026-09-09 | 1 |
<!-- stats:end -->

## Summary
Commas needed to write every number from 1 to n (n < 10⁶).

## Accepted solution
```python
class Solution:
    def countCommas(self, n: int) -> int:
        return n - 999 if n > 999 else 0
```

## Complexity
Every number ≥ 1000 has one comma: `n − 999`. Time O(1), space O(1).

## Notes
_To add._
