# 3751. Total Waviness of Numbers in Range I

**Difficulty:** Medium · **Topics:** Math, Dynamic Programming, Enumeration · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/total-waviness-of-numbers-in-range-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 255 ms | 61.0% | 19.4 MB | 26.3% | 2026-06-04 | 2 |
<!-- stats:end -->

## Summary
Total count of peaks and valleys across the digits of every number in [num1, num2].

## Accepted solution
```python
class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        ct = 0
        for num in range(num1, num2+1):
            num_str = str(num)
            if len(num_str) >= 3:
                for digit in range(1, len(num_str)-1):
                    if num_str[digit-1] < num_str[digit] and num_str[digit] > num_str[digit+1]:
                        ct += 1
                    if num_str[digit-1] > num_str[digit] and num_str[digit] < num_str[digit+1]:
                        ct += 1
        return ct
```

## Complexity
Check each number's interior digits. Time O((num2 − num1) · d), space O(d).

## Notes
_To add._
