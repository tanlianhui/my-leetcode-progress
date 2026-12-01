# 2553. Separate the Digits in an Array

**Difficulty:** Easy · **Topics:** Array, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/separate-the-digits-in-an-array/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 7 ms | 7.4% | 19.4 MB | 34.5% | 2026-06-09 | 1 |
<!-- stats:end -->

## Summary
Split every number into its digits, keeping order.

## Accepted solution
```python
class Solution:
    def separateDigits(self, nums: List[int]) -> List[int]:
        output = []
        for num in nums:
            digits = list(str(num))
            output += [int(digit) for digit in digits]
        return output
```

## Complexity
String conversion. Time O(total digits), space O(total digits).

## Notes
_To add._
