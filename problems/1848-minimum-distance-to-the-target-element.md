# 1848. Minimum Distance to the Target Element

**Difficulty:** Easy · **Topics:** Array · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-distance-to-the-target-element/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 53.4% | 2026-06-09 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def getMinDistance(self, nums: List[int], target: int, start: int) -> int:
        result = len(nums)
        for i in range(len(nums)):
            if nums[i] == target:
                result = min(result, abs(i - start))
        return result
```

## Complexity
_To add._

## Notes
_To add._
