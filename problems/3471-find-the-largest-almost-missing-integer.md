# 3471. Find the Largest Almost Missing Integer

**Difficulty:** Easy · **Topics:** Array, Hash Table · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-the-largest-almost-missing-integer/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 21.9% | 2026-08-18 | 7 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
from collections import Counter

class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        freq = Counter(nums)

        if k == len(nums):
            return max(nums)

        if k == 1:
            candidates = [x for x in nums if freq[x] == 1]
        else:
            candidates = [x for x in [nums[0], nums[-1]] if freq[x] == 1]

        return max(candidates) if candidates else -1
```

## Complexity
_To add._

## Notes
_To add._
