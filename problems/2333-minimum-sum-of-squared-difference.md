# 2333. Minimum Sum of Squared Difference

**Difficulty:** Medium · **Topics:** Greedy, Counting, Array · **Status:** 🟡 Unfinished (one bug left)
**Link:** https://leetcode.com/problems/minimum-sum-of-squared-difference/

## Summary
You may change elements of two arrays by ±1, up to `k1` and `k2` times in total. Minimise the sum of `(nums1[i] - nums2[i])²`.

## My attempts

### Attempt 1: greedy, one unit at a time
```python
class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        ls = []
        for i, j in zip(nums1, nums2):
            ls.append(abs(i-j))
        for _ in range(k1+k2):
            ls.sort()
            ls[-1] -= 1 if ls[-1] > 0 else 0
        return sum([i**2 for i in ls])
```
Idea is right (always shrink the biggest difference; `k1` and `k2` can be pooled), but TLE: `k1 + k2` can be 2×10⁹, each step sorts.

### Latest attempt: counting sweep from the max value down
```python
from collections import defaultdict
class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        diffs = [abs(a - b) for a, b in zip(nums1, nums2)]
        max_d = max(diffs)
        cnt = [0] * (max_d + 1)
        for i in diffs:
            cnt[i] += 1
        k = k1 + k2
        for v in range(max_d, 0, -1):
            if k >= cnt[v]:
                k -= cnt[v]
                cnt[v-1] += cnt[v]
                cnt[v] = 0
            else:
                k = 0
                cnt[v-1] += k
                cnt[v] -= k
                break

        return sum(i*i*v for i,v in enumerate(cnt))
```

## To do
- In the `else` branch, `k = 0` runs **before** `k` is used, so the partial spend moves nothing. Example 2 returns 57 instead of 43. Where should `k = 0` go?
- Remove the unused `defaultdict` import.
- In the final `enumerate`, `v` means "count", while in the main loop `v` means "value". Rename one.

Test: `nums1 = [1,4,10,12], nums2 = [5,8,6,9], k1 = 1, k2 = 1` → 43.

## Complexity (once fixed)
Time O(n + max_d), space O(max_d).

## Notes
- "Lower a water line from the top": bars above the line get cut to it.
- Loop over **values**, not over `k`. Keep `k` as a budget variable.
- Order of statements matters: use a value before you reset it.

## Claude's review
- `range(max_d, 0, -1)` counts down.
- `defaultdict` is in `collections`, not `typing`.
