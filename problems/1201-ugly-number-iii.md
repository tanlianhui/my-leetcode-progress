# 1201. Ugly Number III

**Difficulty:** Medium · **Topics:** Binary Search, Math, Inclusion–Exclusion · **Status:** 🟡 Unfinished (Memory Limit Exceeded)
**Link:** https://leetcode.com/problems/ugly-number-iii/

## Summary
Return the `n`th positive integer divisible by `a`, `b` or `c`.

## Latest attempt: list one LCM period, then wrap
```python
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        LCM = lcm(*(a,b,c))
        ct = 1
        d = dict()
        for i in range(1,LCM+1):
            if i % a == 0 or i % b == 0 or i % c == 0:
                d[ct] = i
                ct += 1
        if n > ct: # LCM's position
            return n//ct*LCM + d[n%ct]
        else:
            return d[n]
```
MLE on `n = 10⁹, a = 2, b = 217983653, c = 336916467`: the LCM is around 10¹⁷, so the period is far too long to list.

Also: `ct` ends one above the real count, and `d[n % ct]` looks up `d[0]` when `n` is an exact multiple.

## To do
1. **Count, don't list**: how many ugly numbers are ≤ x? Inclusion–exclusion: add `x // a` etc., subtract pairs (`lcm` of each pair), add back the triple. O(1).
2. **Binary search on the answer**: the count only grows with `x`, so find the **smallest** `x` whose count ≥ n. Answer ≤ 2×10⁹. Which binary-search style fits "first x that reaches n"?

Check: `n=3, a=2, b=3, c=5` → 4 (count(4) = 3, count(3) = 2).

## Notes
- Binary search works over answer values, not just array indices, whenever a condition is monotonic.
