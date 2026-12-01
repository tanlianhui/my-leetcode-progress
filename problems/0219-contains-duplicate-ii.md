# 219. Contains Duplicate II

**Difficulty:** Easy · **Topics:** Hash Table, Sliding Window · **Status:** ✅ Solved · 🟡 sliding-window version not written yet
**Link:** https://leetcode.com/problems/contains-duplicate-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 53 ms | 66.6% | 39.2 MB | 60.0% | 2026-11-03 | 6 |
<!-- stats:end -->

## Summary
Are there two equal values at indices at most `k` apart?

## First error
`if i not in d:` checked the **index** against keys that are **values**, giving `KeyError: 2`.

## Final solution: last index per value
```python
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        d = dict()
        for i, n in enumerate(nums):
            if n in d and i - d[n] <= k:
                return True
            else:
                d[n] = i
        return False
```
Polish: the `else` isn't needed after `return`.

## Complexity
Time O(n), space O(n).

## Notes
- Keeping only the **latest** index is enough: later elements only care about the nearest earlier occurrence.

## To do: sliding window set, O(min(n, k)) space
Keep a set of only the last `k` values.
1. If `n` is already in the window, what does that mean?
2. Add `n`.
3. When the window gets too big, which element leaves? (Index in terms of `i` and `k`.)

Order matters. Trace `nums = [1,0,1,1], k = 1`. Same pattern: LC643, LC1456, LC220.
