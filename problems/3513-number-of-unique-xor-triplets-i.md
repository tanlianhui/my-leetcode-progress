# 3513. Number of Unique XOR Triplets I

**Difficulty:** Medium · **Topics:** Array, Math, Bit Manipulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/number-of-unique-xor-triplets-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 19.7% | 34.1 MB | 10.6% | 2026-07-24 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1
        elif len(nums) == 2:
            return 2
        else:
            msb = len(nums).bit_length() - 1
            return 2 ** (msb+1)
```

## Complexity
_To add._

## Notes
_To add._
