# 3964. Minimum Lights to Illuminate a Road

**Difficulty:** Medium · **Topics:** Array, Prefix Sum · **Status:** ✅
**Link:** https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 310 ms | 24.14% | 31.21 MB | 60.30% | 2026-12-30 | — |
<!-- stats:end -->

## Summary
Road positions 0..n−1. A bulb at `i` with value `v > 0` lights `[i−v, i+v]` (clamped). Each added bulb lights 3 consecutive positions. Return the fewest added bulbs so every position is lit.

## My attempts

### Attempt 1: mark every lit position (Time Limit Exceeded)
```python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        lit = [0] * n
        for idx, l in enumerate(lights):
            if l: 
                for i in range(max(0, idx - l), min(idx + l + 1, n)):
                    lit[i] = 1
        if sum(lit) == len(lit): return 0
        lit = [str(i) for i in lit]
        splitted = "".join(lit).split("1")
        ct = 0
        for s in splitted:
            if len(s) == 1: ct += 1
            else: ct += len(s) // 2
        return ct
```
What went wrong:
- Marking each covered position one by one is O(n·v), up to O(n²).
- Gap formula `len // 2` is wrong: a dark run of 6 needs 2 bulbs (at positions 1 and 4), not 3. Correct: `ceil(g / 3)` = `(g − 1) // 3 + 1` = `(g + 2) // 3`, which also gives 0 for g = 0 (no special cases).

### Idea that doesn't work: sweep in bulb-index order
Bulbs also light to the left, so a later bulb can cover positions already counted as dark. `lights = [0,0,0,0,1,0,9]`: at idx 4, positions 0..2 look dark, but idx 6 (v = 9) covers everything → answer 0. Intervals must be visited in **start** order.

### Attempt 2: reach array, but sweep over values
```python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        reach = [-1] * n
        for i, l in enumerate(lights):
            if l: reach[max(0, i-l)] = min(i+l, n-1)
        far, g = -1, [0]
        for pos in reach:
            if pos > 0: far = pos
            if pos >= far:
                g[-1] += 1 
            else:
                g.append(0)
        return sum([(i+2)//3 for i in g])
```
What went wrong:
- `for pos in reach` iterates values (end positions), not positions.
- Lit/dark test backwards: a position is lit when `idx <= far`.
- `far = pos` overwrites; `far` must only grow (`max`), and an end of 0 is valid.
- Fill uses `=`, so a later, weaker bulb at the same start overwrites a stronger one.
- `lights = [2,0,0,0,0,0,0]` returned 1, expected 2.

### Attempt 3: correct sweep, two leftovers (accepted, 304 ms, beats 25.79%)
```python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        reach = [-1] * n
        for i, l in enumerate(lights):
            if l: reach[max(0, i-l)] = min(i+l, n-1)
        far, run, total = -1, 0, 0
        for idx, end in enumerate(reach):
            far = max(far, end)
            if idx > far:                # dark
                run += 1.                # extend the current dark run
            else:                        # lit: the dark run (if any) just ended
                total += (run + 2) // 3  # bulbs for that run
                run = 0                  # reset
        total += (run + 2) // 3          # the road may end in the dark
        return int(total)
```
What went wrong:
- `run += 1.` makes `run` a float; `int(total)` hid it.
- Fill still overwrites. LeetCode's tests missed it, but `lights = [9,1,0,0,0,0,0,0,0,0]` fails: idx 1's start clamps to 0 and replaces `reach[0] = 9` with 2 → returns 3, expected 0. Only clamped starts can collide this way (unclamped same start ⇒ later bulb reaches further).

## Final solution
```python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        reach = [-1] * n
        for i, l in enumerate(lights):
            if l:
                start = max(0, i - l)
                end = min(i + l, n - 1)
                reach[start] = max(reach[start], end)
        far, run, total = -1, 0, 0
        for idx, end in enumerate(reach):
            far = max(far, end)
            if idx > far:                # dark
                run += 1                 # extend the current dark run
            else:                        # lit: the dark run (if any) just ended
                total += (run + 2) // 3  # bulbs for that run
                run = 0                  # reset
        total += (run + 2) // 3          # the road may end in the dark
        return total
```

## Complexity
Time O(n), space O(n) for `reach`.

## Notes
- Jump-Game pattern: `reach[start] = furthest end` for intervals starting there, then sweep positions keeping `far = max(far, reach[pos])`. Visits intervals in start order without sorting.
- Alternatives: sort intervals by start (O(n log n)), or difference array `+1 at start, −1 at end+1` (prefix sum > 0 ⇒ lit).
- `ceil(a / b)` with integers: `(a + b − 1) // b`.
- When storing "best per key", use `max`, never plain `=`.
- Close the last run after the loop.
- Passing LeetCode's tests doesn't prove correctness: build edge cases (clamping, collisions) yourself.

## To do
