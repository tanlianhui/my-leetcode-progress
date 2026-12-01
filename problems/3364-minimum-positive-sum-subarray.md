# 3364. Minimum Positive Sum Subarray

**Difficulty:** Easy · **Topics:** Prefix Sum, Sliding Window · **Status:** ✅ Solved (brute force) · 🟡 prefix-sum version has one bug
**Link:** https://leetcode.com/problems/minimum-positive-sum-subarray/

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

## Latest attempt: prefix sums
```python
class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        # prefix sums
        P = dict()
        P[0] = 0
        for i, v in enumerate(nums):
            P[i+1] = P[i] + v
        minimum = float('inf')
        for i in range(len(nums)):
            for L in range(l, r + 1):
                if i + L > len(nums): break
                s = P[L] - P[i]
                if 0 < s and s < minimum: minimum = s
        return minimum if minimum != float('inf') else -1
```

## To do
- `P[L]` is the sum of the first `L` elements from index 0; the subarray ends at `i + L`. Test that exposes it: `nums = [5,1,1], l = r = 2` → expected 2.

Other tests: `[3,-2,1,4]`, 2, 3 → 1; `[-2,2,-3,1]`, 2, 3 → -1; `[1,2,3,4]`, 2, 4 → 3.

## Notes
- Prefix sums: `P[k]` = sum of the first `k` elements, `P[0] = 0`, so `sum(nums[i:j]) = P[j] - P[i]` in O(1).
- Running-sum alternative: for fixed `i`, extend one element at a time, O(n · r).
- `0 < s < minimum` is a chained comparison.
- Test cases where the best answer starts at index 0 hide index bugs.
- Same idea: LC303, LC560, LC724, LC1352.
