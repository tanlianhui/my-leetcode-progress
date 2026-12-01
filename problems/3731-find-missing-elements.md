# 3731. Find Missing Elements

**Difficulty:** Easy · **Topics:** Array, Hash Table, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-missing-elements/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 69.8% | 19.1 MB | 66.0% | 2026-08-04 | 1 |
<!-- stats:end -->

## Summary
Numbers missing between the array's min and max.

## Accepted solution
```python
class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        nums.sort()
        m, M = nums[0], nums[-1]
        res = []
        for i in range(m, M):
            if i not in nums:
                res.append(i)
        return res
```

## Complexity
`not in nums` on a list: time O(n·R) for range R, space O(n). A set would make it O(n + R).

## Notes
_To add._
