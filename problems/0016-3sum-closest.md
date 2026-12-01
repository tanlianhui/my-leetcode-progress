# 16. 3Sum Closest

**Difficulty:** Medium · **Topics:** Array, Two Pointers, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/3sum-closest/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 379 ms | 69.1% | 19.3 MB | 22.4% | 2026-09-16 | 6 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        closest = nums[0]+nums[1]+nums[2]
        for i in range(len(nums)-2):
            left, right= i+1, len(nums)-1
            while left < right:
                current = nums[i] + nums[left] + nums[right]
                if abs(current - target) < abs(closest - target):
                    closest = current  
                if current > target:
                    right -= 1
                elif current < target:
                    left += 1
                else:
                    return current
        return closest
```

## Complexity
_To add._

## Notes
_To add._
