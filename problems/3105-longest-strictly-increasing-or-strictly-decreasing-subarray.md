# 3105. Longest Strictly Increasing or Strictly Decreasing Subarray

**Difficulty:** Easy · **Topics:** Array · **Status:** ✅ Solved (first version) · 🟡 refactor has one typo
**Link:** https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/

## Summary
Length of the longest strictly increasing or strictly decreasing contiguous run.

## Solution 1: difference list (passes)
```python
class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        diff = [i-j for i, j in zip(nums + [0], [0] + nums)]
        increasing, decreasing, maximum = 0, 0, 0
        for d in diff[1:-1]:
            if d > 0:
                increasing += 1
                decreasing = 0
                maximum = max(maximum, increasing, decreasing)
            elif d < 0:
                increasing = 0
                decreasing += 1
                maximum = max(maximum, increasing, decreasing)
            else:
                increasing, decreasing = 0, 0
        return maximum + 1
```

## Latest refactor
```python
class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        increasing, decreasing, maximum = 1, 1, 1
        for i, j in zip(nums, nums[1:]):
            if j-i > 0:
                increasing += 1
                decreasing = 1
            elif j-1 < 0:
                increasing = 1
                decreasing += 1
            else:
                increasing, decreasing = 1, 1
            maximum = max(maximum, increasing, decreasing)
        return maximum
```

## To do
- `j-1 < 0` is the digit 1, not `i`. Since `nums[i] >= 1`, it's never true, so `[3,2,1]` returns 1. Writing `j > i` / `j < i` avoids subtraction typos.

Tests: `[1]` → 1, `[1,2,3]` → 3, `[3,2,1,1]` → 3, `[1,4,3,3,2]` → 2.

## Notes
- `zip(nums, nums[1:])` gives neighbour pairs; no padding needed.
- Running max must include itself: `max(maximum, ...)`, else you only keep the last run.
- Counting elements (start at 1) matches the question's "length" wording.
- With `n <= 50`, runtime differences are noise.
