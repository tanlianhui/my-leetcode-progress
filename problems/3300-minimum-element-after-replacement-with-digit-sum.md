# 3300. Minimum Element After Replacement With Digit Sum

**Difficulty:** Easy · **Topics:** Array, Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-element-after-replacement-with-digit-sum/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 6 ms | 34.4% | 19.2 MB | 36.5% | 2026-06-09 | 3 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def minElement(self, nums: List[int]) -> int:
        minimum = -1
        for num in nums:
            digits = list(str(num))
            num_sum = sum([int(digit) for digit in digits])
            if (minimum < 0) or (num_sum < minimum):
                minimum = num_sum
        return minimum
```

## Complexity
_To add._

## Notes
_To add._
