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
Most ice-cream bars you can buy with a coin budget.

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
Greedy: sort, buy cheapest first. Time O(n log n), space O(n) worst case for the sort.

## Notes
_To add._
