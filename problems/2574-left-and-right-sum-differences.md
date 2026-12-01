# 2574. Left and Right Sum Differences

**Difficulty:** Easy · **Topics:** Array, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/left-and-right-sum-differences/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 127 ms | 17.2% | 19.4 MB | 61.0% | 2026-06-08 | 1 |
<!-- stats:end -->

## Summary
For each index, |sum of left part − sum of right part|.

## Accepted solution
```python
class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        answer = []

        for i in range(len(nums)):
            if i == 0:
                leftSum = 0
            else:
                leftSum = sum(nums[:i])
            if i == len(nums):
                rightSum = 0
            else:
                rightSum = sum(nums[i+1:])

            answer.append(abs(leftSum - rightSum))

        return answer
```

## Complexity
Slices are re-summed each time: time O(n²), space O(n). Running prefix sums would make it O(n).

## Notes
_To add._
