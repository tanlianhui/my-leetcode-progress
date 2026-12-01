# 412. Fizz Buzz

**Difficulty:** Easy · **Topics:** Math, String, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/fizz-buzz/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 41.5% | 19.7 MB | 16.3% | 2026-11-05 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        res = []
        for i in range(1,n+1):
            if i % 15 == 0: res.append("FizzBuzz")
            elif i % 5 == 0: res.append("Buzz")
            elif i % 3 == 0: res.append("Fizz")
            else:
                res.append(str(i))
        return res
```

## Complexity
_To add._

## Notes
_To add._
