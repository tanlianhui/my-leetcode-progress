# 2295. Replace Elements in an Array

**Difficulty:** Medium · **Topics:** Array, Hash Table, Simulation · **Status:** ✅
**Link:** https://leetcode.com/problems/replace-elements-in-an-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 62 ms | 80.32% | 67.72 MB | 27.17% | 2026-12-14 | — |
<!-- stats:end -->

## Summary
Array of distinct numbers. Each operation `[old, new]` replaces `old` (guaranteed present) with `new` (guaranteed absent). Return the final array.

## My attempts

### Attempt 1: value → index dict + reverse dict (accepted, 80 ms, beats 25.85%)
```python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = dict()
        for i, v in enumerate(nums):
            d[v] = i
        for o1, o2 in operations:
            d[o2] = d[o1]
            d.pop(o1)
        reverse_d = dict()
        for k, v in d.items():
            reverse_d[v] = k
        return [reverse_d[i] for i in range(len(nums))]
```
What could be better: kept the dict correct after each replacement (the key trap), but rebuilt the array from a second dict at the end. That's an extra pass and O(n) extra memory. `d.pop(o1)` returns the index, so the two dict lines can merge.

### Attempt 2: in-place, one-liner dict update (accepted, 72 ms, beats 44.83%)
```python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {v:i for i, v in enumerate(nums)}
        for o1, o2 in operations:
            d[o2] = d.pop(o1)
            nums[d[o2]] = o2
        return nums
```

### Attempt 3: `KeyError`
Split into `idx = d.pop(o1)` but dropped the `d[o2] = idx` part, so `new` was never registered. A later operation on it (`[1, 3]` then `[3, 5]`) failed with `KeyError: 3`.

## Final solution
```python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {v:i for i, v in enumerate(nums)}
        for o1, o2 in operations:
            idx = d.pop(o1)
            d[o2] = idx
            nums[idx] = o2
        return nums
```

## Complexity
Time O(n + m), space O(n) for the dict.

## Notes
- `list.index` is O(n) per lookup; a value → index dict makes it O(1). Works because values are distinct.
- After replacing, move the index from the old key to the new key so later operations on `new` still work.
- `dict.pop(key)` returns the removed value. When splitting `d[new] = d.pop(old)`, keep both halves: remove old key *and* register new key.
- Write into `nums` during the loop instead of rebuilding it afterwards.

## To do
