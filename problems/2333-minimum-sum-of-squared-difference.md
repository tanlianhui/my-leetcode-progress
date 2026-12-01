# 2333. Minimum Sum of Squared Difference

**Difficulty:** Medium · **Topics:** Greedy, Counting, Array · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-sum-of-squared-difference/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 152 ms | 53.7% | 38.8 MB | 34.0% | 2026-10-16 | 3 |
<!-- stats:end -->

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

### Attempt 2: counting sweep (bug: `k = 0` too early)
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

In the `else` branch, `k = 0` ran before `k` was used, so the partial spend moved nothing (57 instead of 43).

## Final solution
```python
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
                cnt[v-1] += k
                cnt[v] -= k
                k = 0
                break

        return sum(v*v*c for v,c in enumerate(cnt))
```
Tests: example 1 → 579, example 2 → 43, `[1]`/`[5]` with k1=10 → 0.

## Complexity
Time O(n + max_d), space O(max_d).

## Notes
- "Lower a water line from the top": bars above the line get cut to it.
- Loop over **values**, not over `k`. Keep `k` as a budget variable.
- Order of statements matters: use a value before you reset it.

## Claude's review
- `range(max_d, 0, -1)` counts down.
- `defaultdict` is in `collections`, not `typing`.
