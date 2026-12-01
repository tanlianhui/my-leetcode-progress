# 3718. Smallest Missing Multiple of K

**Difficulty:** Easy · **Topics:** Array, Hash Table · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/smallest-missing-multiple-of-k/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 33.7% | 2026-08-31 | 2 |
<!-- stats:end -->

## Summary
Smallest positive multiple of k not in the array.

## Accepted solution
```python
from itertools import count
class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        clean_nums = set(nums)
        for multiple in count(k, k):
            if multiple not in clean_nums:
                return multiple
```

## Complexity
Set + count upward in steps of k. Time O(n), space O(n).

## Notes
_To add._
