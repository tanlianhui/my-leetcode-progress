# 1833. Maximum Ice Cream Bars

**Difficulty:** Medium · **Topics:** Array, Greedy, Sorting, Counting Sort · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-ice-cream-bars/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 75 ms | 75.6% | 32 MB | 40.1% | 2026-06-23 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        costs.sort()
        ct = 0
        for cost in costs:
            if coins >= cost:
                coins -= cost
                ct += 1
            else:
                break
        return ct
```

## Complexity
_To add._

## Notes
_To add._
