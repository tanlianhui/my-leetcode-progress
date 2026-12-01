# 1357. Apply Discount Every n Orders

**Difficulty:** Medium · **Topics:** Array, Hash Table, Design · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/apply-discount-every-n-orders/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 22 ms | 85.5% | 30.8 MB | 25.4% | 2026-12-01 | 1 |
<!-- stats:end -->

## Summary
Design a cashier that applies a discount to every n-th bill.

## Accepted solution
```python
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.ct = 0
        self.n = n
        self.discount = discount
        self.prices = {i:p for i, p in zip(products, prices)}
        return None

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.ct += 1
        subtotal = 0
        for p, a in zip(product, amount):
            subtotal += self.prices[p] * a
        if self.ct % self.n == 0: subtotal *= (100 - self.discount) / 100
        return subtotal


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
```

## Complexity
Price dict built once. `getBill` is O(k) for k items; space O(p) for the price table.

## Notes
_To add._
