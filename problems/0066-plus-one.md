# 66. Plus One

**Difficulty:** Easy · **Topics:** Array, Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/plus-one/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 34 ms | 0.0% | 17.5 MB | 100.0% | 2024-01-17 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        total = 0
        digits.reverse()
        for i in range(len(digits)):
            d =  digits[i] * (10 ** i)
            print(d)
            total += d
        total += 1
        result = [int(x) for x in list(str(total))]
        return result
```

## Complexity
_To add._

## Notes
_To add._
