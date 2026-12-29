# 3842. Toggle Light Bulbs

**Difficulty:** Easy · **Topics:** Array, Hash Table, Simulation, Sorting · **Status:** ✅
**Link:** https://leetcode.com/problems/toggle-light-bulbs/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 86.84% | 19.35 MB | 8.65% | 2026-12-29 | — |
<!-- stats:end -->

## Summary
100 bulbs start off; each array element toggles that bulb. Return the bulbs left on, ascending. A bulb is on iff it was toggled an odd number of times.

## My attempts

### Attempt 1: `Counter` + odd counts (accepted, 5 ms, beats 26.46%)
```python
from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        c = Counter(bulbs)
        ls = [k for k, v in c.items() if v % 2]
        ls.sort()
        return ls
```
Correct parity insight. Could toggle directly instead of counting; `sort` + `return` → `return sorted(...)`.

### Attempt 2: set symmetric difference (accepted, 4 ms, beats 45.61%)
```python
from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s = set()
        for b in bulbs:
            s ^= {b}
        return sorted(list(s))
```
Leftover unused `Counter` import; `sorted(list(s))` makes an extra copy (`sorted` takes any iterable).

## Final solution
```python
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s = set()
        for b in bulbs:
            s ^= {b}
        return sorted(s)
```

## Complexity
Time O(n + u log u) for u distinct bulbs (u ≤ 100), space O(u).

## Notes
- Set symmetric difference `^` toggles: `s ^= {x}` removes `x` if present, adds it if absent (same idea as XOR).
- `sorted()` accepts any iterable and returns a new list; no `list(...)` needed.
- Alternative (not tried): 101-slot bool array read from 1 to 100 gives sorted output with no sort (counting-sort idea).
- `{b}` builds a tiny set each step; `discard`/`add` with an `in` check avoids it.

## To do
