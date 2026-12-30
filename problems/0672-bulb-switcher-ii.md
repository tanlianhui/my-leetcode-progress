# 672. Bulb Switcher II

**Difficulty:** Medium · **Topics:** Math, Bit Manipulation, Depth-First Search, Breadth-First Search · **Status:** ✅
**Link:** https://leetcode.com/problems/bulb-switcher-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.23 MB | 34.25% | 2026-12-30 | — |
<!-- stats:end -->

## Summary
n bulbs all on, four buttons (all / even labels / odd labels / labels 3k+1). Exactly `presses` presses. How many distinct final light patterns are possible?

## My attempts

### Starting idea
```python
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # the upper limit of unique statuses is 2 ** n;
        # the order does not matter, what matters is
        # "How many odd-number flips" can appear in *presses* times of pressing
```
Right direction: order doesn't matter and only each button's parity matters. 2ⁿ bound is far too loose.

### Hint path
- Button parities → only 2⁴ = 16 patterns, regardless of `presses`.
- A pattern with `c` odd buttons is reachable iff `c ≤ presses` and `presses − c` is even (extra presses cancel in pairs).
- First 3 bulbs determine everything. Not a "reflection": bulb 5 ≡ bulb 3, bulb 6 ≡ bulb 2, and bulb 4 = bulb 1 ⊕ bulb 2 ⊕ bulb 3 (by which buttons flip each). So `n → min(n, 3)`.
- Different patterns can give the same lights (B1 = B2 + B3), so count distinct results with a set of tuples.

## Final solution
```python
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = min(n, 3)                            # bulbs that matter
        seen = set()
        for mask in range(16):                   # every odd/even pattern of the 4 buttons
            c = bin(mask).count('1')              # how many buttons are pressed an odd number of times
            if c > presses or (presses - c) % 2:  # unreachable with exactly `presses` presses
                continue
            lights = [1] * m                      # all bulbs on; index 0 is label 1
            for label in range(1, m + 1):
                flip = 0                                         # decides whether that bulb is flipped or not
                if mask & 1: flip ^= 1                           # Button 1: every bulb
                if mask & 2 and label % 2 == 0: flip ^= 1        # Button 2: even labels
                if mask & 4 and label % 2 == 1: flip ^= 1        # Button 3: odd labels
                if mask & 8 and (label - 1) % 3 == 0: flip ^= 1  # Button 4: labels 3k+1
                lights[label - 1] ^= flip
            seen.add(tuple(lights))                    # must be hashable
        return len(seen)
```

## Complexity
Time O(1) (≤ 16 patterns × 3 bulbs), space O(1).

## Notes
- Toggle problems: pressing twice cancels → think in parities (XOR), not sequences.
- "Exactly k moves" reachability: minimum moves ≤ k and same parity as k.
- Find the period / dependency of positions to shrink n.
- Lists aren't hashable; store `tuple(...)` (or an int bitmask) in a set.
- `mask.bit_count()` (3.10+) counts 1 bits directly; `label % 3 == 1` is simpler than `(label - 1) % 3 == 0`.

## To do
- Optional: derive the closed-form case table by printing results for small `m` and `presses`.
