# 2958. Length of Longest Subarray With at Most K Frequency

**Difficulty:** Medium · **Topics:** Array, Hash Table, Sliding Window · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 237 ms | 92.7% | 35.3 MB | 51.4% | 2026-08-12 | 5 |
<!-- stats:end -->

## Summary
Longest subarray where no value appears more than k times.

## Accepted solution
```python
from collections import defaultdict
class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        left = 0
        mp = defaultdict(int)
        result = 0
        for right in range(len(nums)):
            mp[nums[right]] += 1
            while mp[nums[right]] > k:
                mp[nums[left]] -= 1
                left += 1
            result = max(result, right - left + 1)
        return result
```

## Complexity
Sliding window with a frequency map. Time O(n), space O(n).

## Notes
_To add._
