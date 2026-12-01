# 136. Single Number

**Difficulty:** Easy · **Topics:** Array, Bit Manipulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/single-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 648 ms | 10.1% | 21.3 MB | 47.0% | 2026-09-10 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        appeared = []
        for i in nums:
            if i not in appeared:
                appeared.append(i)
            else:
                appeared.remove(i)
        return appeared[0]
```

## Complexity
_To add._

## Notes
_To add._
