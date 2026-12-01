# 3741. Minimum Distance Between Three Equal Elements II

**Difficulty:** Medium · **Topics:** Array, Hash Table · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-distance-between-three-equal-elements-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 333 ms | 83.0% | 50.4 MB | 52.7% | 2026-06-15 | 2 |
<!-- stats:end -->

## Summary
Same as 3740 with larger inputs.

## Accepted solution
```python
class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        mp = dict()
        for i in range(len(nums)):
            if nums[i] not in mp:
                mp[nums[i]] = []
            mp[nums[i]].append(i)

        minimum = 2*len(nums)
        ct = 0
        for ls in mp.values():
            if len(ls) >= 3:
                for i in range(len(ls)-2):
                    minimum = min(2 * (ls[i+2] - ls[i]), minimum)
            else:
                ct += 1
        if ct == len(mp):
            return -1
            
        return minimum
```

## Complexity
Index lists per value, consecutive triples. Time O(n), space O(n).

## Notes
_To add._
