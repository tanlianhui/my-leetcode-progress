# 2144. Minimum Cost of Buying Candies With Discount

**Difficulty:** Easy · **Topics:** Array, Greedy, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-cost-of-buying-candies-with-discount/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 53.5% | 19.1 MB | 61.9% | 2026-06-04 | 1 |
<!-- stats:end -->

## Summary
Min cost when every third candy (the cheapest of each group) is free.

## Accepted solution
```python
class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        cost.sort()
        print(cost)
        cost_sorted = cost[::-1]
        sum = 0
        for i in range(len(cost_sorted)):
            if i%3 != 2:
                sum += cost_sorted[i]
        return sum
```

## Complexity
Sort descending, skip every third. Time O(n log n), space O(n). Leftover `print`; `sum` shadows the built-in.

## Notes
_To add._
