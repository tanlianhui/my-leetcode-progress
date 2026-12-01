# 228. Summary Ranges

**Difficulty:** Easy · **Topics:** Array · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/summary-ranges/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 38.6% | 2026-11-03 | 2 |
<!-- stats:end -->

## Summary
Summarise a sorted unique array as ranges like `"0->2"`.

## Accepted solution
```python
class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        if not nums: return []
        res = [str(nums[0])]
        prev = nums[0]
        for i in range(1, len(nums)):
            print(nums[i], res)
            if nums[i] - prev != 1: # gapped
                if ">" not in res[-1] and int(res[-1]) != prev:
                    res[-1] += f"->{prev}"
                res.append(str(nums[i]))
            elif i == len(nums) - 1:
                res[-1] += f"->{nums[i]}"
            prev = nums[i]

        return res
```

## Complexity
One pass tracking the previous value. Time O(n), space O(n) for the output. Leftover `print` inside the loop.

## Notes
_To add._
