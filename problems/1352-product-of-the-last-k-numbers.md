# 1352. Product of the Last K Numbers

**Difficulty:** Medium · **Topics:** Design, Prefix Product · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/product-of-the-last-k-numbers/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 137 ms | 39.0% | 33.1 MB | 99.9% | 2026-11-23 | 3 |
<!-- stats:end -->

## Summary
Design a stream with `add(num)` and `getProduct(k)` (product of the last `k` numbers).

## First attempt (too slow)
```python
class ProductOfNumbers:
    def __init__(self):
        self.stack = []

    def add(self, num: int) -> None:
        self.stack.append(num)
        return None

    def getProduct(self, k: int) -> int:
        product = 1
        for i in self.stack[-k:]: product *= i
        return product
```
`getProduct` is O(k); with up to 4×10⁴ calls and `k` up to 4×10⁴, that's about 1.6×10⁹ steps.

## Final solution: prefix products with reset on 0
```python
class ProductOfNumbers:
    def __init__(self):
        self.P = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.P = [1]               # forget everything before the 0
        else:
            self.P.append(self.P[-1]*num)

    def getProduct(self, k: int) -> int:
        if len(self.P) <= k:           # window reaches past the last 0
            return 0
        return self.P[-1] // self.P[-k-1]
```

## Complexity
Both operations O(1).

## Notes
- Prefix products: same idea as prefix sums, with division instead of subtraction and `P[0] = 1`.
- A 0 makes every later prefix 0, so reset. Anything before the 0 is irrelevant for windows after it.
- `P` never holds a 0, so `0 in P[-k:]` can never detect one (and slicing is O(k) anyway). The window reaches the 0 exactly when `k` is at least `len(P)`.
- For design problems, check per-call cost × number of calls.
