# 3740. Minimum Distance Between Three Equal Elements I

**Difficulty:** Easy · **Topics:** Array, Hash Table · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-distance-between-three-equal-elements-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 5 ms | 50.5% | 19.4 MB | 17.7% | 2026-06-10 | 2 |
<!-- stats:end -->

## Summary
Min distance of a triple of equal elements, where distance is 2 × (last − first index).

## Accepted solution
```python
class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        mp = dict()
        for i in range(len(nums)):
            if nums[i] not in mp:
                mp[nums[i]] = [i]
            else:
                mp[nums[i]].append(i)

        ct = 0
        min_distance = len(nums)*2
        for positions in mp.values():
            if len(positions) >= 3:
                print(positions)
                for i in range(len(positions)-2):
                    min_distance = min(positions[i+2] - positions[i], min_distance)
                    print(min_distance)
            else:
                ct += 1
        if ct == len(mp):
            return -1
        return 2*min_distance
```

## Complexity
Group indices by value, check consecutive triples. Time O(n), space O(n). Leftover `print`s.

## Notes
_To add._
