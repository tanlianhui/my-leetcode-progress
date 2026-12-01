# 3622. Check Divisibility by Digit Sum and Product

**Difficulty:** Easy · **Topics:** Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/check-divisibility-by-digit-sum-and-product/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 45.4% | 2026-08-31 | 2 |
<!-- stats:end -->

## Summary
Is n divisible by (digit sum + digit product)?

## Accepted solution
```python
class Solution:
    def checkDivisibility(self, n: int) -> bool:
        digit_sum, digit_product = 0, 1
        roll_n = n
        while roll_n:
            digit_sum += roll_n%10
            digit_product *= roll_n%10
            roll_n //= 10
        return True if n % (digit_sum + digit_product) == 0 else False
```

## Complexity
Time O(d), space O(1).

## Notes
_To add._
