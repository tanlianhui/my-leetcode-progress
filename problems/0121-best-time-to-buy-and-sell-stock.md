# 121. Best Time to Buy and Sell Stock

**Difficulty:** Easy · **Topics:** Array, Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 52 ms | 50.4% | 28.5 MB | 89.4% | 2026-06-16 | 3 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float("inf")
        maximum_profit = 0
        for price in prices:
            minimum = min(price, minimum)
            maximum_profit = max(price-minimum, maximum_profit)
    
        return maximum_profit
```

## Complexity
_To add._

## Notes
_To add._
