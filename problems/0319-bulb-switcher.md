# 319. Bulb Switcher

**Difficulty:** Medium · **Topics:** Math, Brainteaser · **Status:** ✅
**Link:** https://leetcode.com/problems/bulb-switcher/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.21 MB | 28.87% | 2026-12-30 | — |
<!-- stats:end -->

## Summary
n bulbs, n rounds; round i toggles every i-th bulb. Count bulbs on at the end.

## My attempts

### Attempt 1: right code, wrong reasoning (accepted, 1 ms, beats 6.51%)
```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        # toggle odd-number times, such as "on-off-on"
        # so that the light is on in the end, so eventually it's
        # how many prime numbers <= n?
        return int(sqrt(n))
```
What went wrong: the comment says primes, but primes have exactly 2 divisors (even) → off. `int(sqrt(n))` counts perfect squares, not primes (n = 10: 4 primes, answer 3). Also float `sqrt` can round just below an integer for huge n.

## Final solution
```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        # toggle odd-number times, such as "on-off-on"
        # so that the light is on in the end, so eventually it's
        # how many perfect-square numbers <= n?
        return isqrt(n)
```

## Complexity
Time O(1) (O(log n) for `isqrt` on big ints), space O(1).

## Notes
- Bulb k is toggled once per divisor of k. Divisors pair up as (d, k/d); a pair collapses only when d = k/d, i.e. k is a perfect square → odd count → on.
- Perfect squares ≤ n: ⌊√n⌋.
- `math.isqrt` is exact integer square root; prefer it over `int(sqrt(n))`.

## To do
- Optional: add the divisor-pairing "why" to the code comment.
