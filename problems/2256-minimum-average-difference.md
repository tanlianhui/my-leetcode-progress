# 2256. Minimum Average Difference

**Difficulty:** Medium · **Topics:** Array, Prefix Sum · **Status:** ✅
**Link:** https://leetcode.com/problems/minimum-average-difference/

## Summary
For each index `i`, take the floored average of the first `i + 1` elements and the floored average of the rest (0 if the rest is empty). Return the index where their absolute difference is smallest, picking the smallest index on ties.

## My attempts

### Attempt 1: two lists of averages (accepted)
```python
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        if len(nums) == 1: return 0

        pre_avg, post_avg = [], []
        accu, total = 0, sum(nums)
        ct, n = 1, len(nums)
        for i in range(len(nums)):
            accu += nums[i]
            pre_avg.append(accu // ct)
            post_avg.append((total - accu) // (n - ct) if n - ct > 0 else 0)
            ct += 1
        
        minimum = 10**5
        for id in range(len(pre_avg)):
            if abs(pre_avg[id] - post_avg[id]) < minimum:
                result = id
                minimum = abs(pre_avg[id] - post_avg[id])
        return result
```
What could be better:
- Two lists built only to be scanned once afterwards: O(n) extra space.
- `ct` always equals `i + 1`.
- `len(nums) == 1` special case is already covered by the `n - ct > 0` guard.
- `minimum = 10**5` only works because of the constraints. If no diff beat it, `result` would be unbound. Start from `float('inf')`.
- `id` shadows a built-in; `abs(...)` computed twice; `range(len(...))` instead of `enumerate`.

### Attempt 2: one `diff` list
Dropped `ct` as a counter, used `inf` and `enumerate`, computed `abs` once. Still two passes plus a `diff` list, and the `len == 1` early return was still there.

## Final solution
```python
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        minimum = float('inf')
        n, accu, total = len(nums), 0, sum(nums)
        for i in range(n):
            accu += nums[i]
            ct = i + 1
            post = (total - accu) // (n - ct) if ct != n else 0
            d = abs(accu // ct - post)
            if d < minimum:
                result = i
                minimum = d
        return result
```

## Complexity
Time O(n), space O(1) extra.

## Notes
- Running prefix sum + `total - accu` gives the suffix sum for free.
- Compare as you go instead of storing values you only scan once.
- Strict `<` keeps the smallest index on ties.

## To do
- Optional: return early once `d == 0` (nothing can beat it, and it's already the smallest such index).
- Optional: initialise `result = 0` before the loop for readability.
