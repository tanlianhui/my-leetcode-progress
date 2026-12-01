# 3364. Minimum Positive Sum Subarray

**Difficulty:** Easy · **Topics:** Prefix Sum, Sliding Window · **Status:** ✅ Solved (brute force and prefix sums)
**Link:** https://leetcode.com/problems/minimum-positive-sum-subarray/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 15 ms | 85.7% | 19.3 MB | 31.3% | 2026-11-16 | 4 |
<!-- stats:end -->

## Summary
Among subarrays with length between `l` and `r` and sum > 0, return the smallest sum, or -1.

## Solution 1: brute force with slicing (passes)
```python
class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        minimum = float("inf")
        for i in range(len(nums)):
            for subarrayLen in range(l, r+1):
                if i + subarrayLen > len(nums): break
                subarraySum = sum(nums[i:i+subarrayLen])
                minimum = min(subarraySum, minimum) if subarraySum > 0 else minimum
                print(minimum, i, subarrayLen)
        return minimum if minimum != float("inf") else -1
```
About O(n · (r−l) · r) because each sum is rebuilt from scratch.

## Solution 2: prefix sums, O(n · (r − l))
```python
class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        # prefix sums
        P = [0] * (len(nums) + 1)
        for i, v in enumerate(nums):
            P[i+1] = P[i] + v
        minimum = float('inf')
        for i in range(len(nums)):
            for L in range(l, r + 1):
                if i + L > len(nums): break               # subarray would run past the end
                s = P[i+L] - P[i]                     # O(1), from P
                if 0 < s < minimum: minimum = s         # positive and smaller than best
        return minimum if minimum != float('inf') else -1
```
Bug on the way: `P[L] - P[i]` instead of `P[i+L] - P[i]`. Exposed by `nums = [5,1,1], l = r = 2` → 2.

Other tests: `[3,-2,1,4]`, 2, 3 → 1; `[-2,2,-3,1]`, 2, 3 → -1; `[1,2,3,4]`, 2, 4 → 3.

## Notes
- Prefix sums: `P[k]` = sum of the first `k` elements, `P[0] = 0`, so `sum(nums[i:j]) = P[j] - P[i]` in O(1).
- Running-sum alternative: for fixed `i`, extend one element at a time, O(n · r).
- `0 < s < minimum` is a chained comparison.
- Test cases where the best answer starts at index 0 hide index bugs.
- Same idea: LC303, LC560, LC724, LC1352.
