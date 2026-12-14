# 2295. Replace Elements in an Array

**Difficulty:** Medium · **Topics:** Array, Hash Table, Simulation · **Status:** ✅
**Link:** https://leetcode.com/problems/replace-elements-in-an-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 72 ms | 44.83% | 67.46 MB | 72.66% | 2026-12-14 | — |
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

## Final solution
```python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {v:i for i, v in enumerate(nums)}
        for o1, o2 in operations:
            d[o2] = d.pop(o1)
            nums[d[o2]] = o2
        return nums
```

## Complexity
Time O(n + m), space O(n) for the dict.

## Notes
- `list.index` is O(n) per lookup; a value → index dict makes it O(1). Works because values are distinct.
- After replacing, move the index from the old key to the new key so later operations on `new` still work.
- `dict.pop(key)` returns the removed value.
- Write into `nums` during the loop instead of rebuilding it afterwards.

## To do
- Optional: `idx = d.pop(o1)` then use `idx` twice to save one lookup.
