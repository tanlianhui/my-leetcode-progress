# 338. Counting Bits

**Difficulty:** Easy · **Topics:** Dynamic Programming, Bit Manipulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/counting-bits/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 98.4% | 20.2 MB | 44.5% | 2026-06-16 | 2 |
<!-- stats:end -->

## Summary
Number of 1 bits for every number from 0 to n.

## Accepted solution
```python
class Solution:
    def countBits(self, n: int) -> List[int]:
        # 6  = 110  → 2 ones
        # 3  = 011  → 2 ones
        # adding a zero on the last digit makes all the digits leftward, meaning that all digits multiple by 2 cuz it's binary

        # ans[i] == ans[i//2]  when i is even
        # ans[i] == ans[i//2] + 1  when i is odd

        # i & 1 only tells you the last bit of i:
        # - If i is even → last bit is 0 → i & 1 == 0
        # - If i is odd → last bit is 1 → i & 1 == 1

        # So the formula becomes:
        ans = [0]*(n+1)
        for i in range(n+1):
            ans[i] = ans[i >> 1] + (i & 1)

        # (i >> 1 is the same as i // 2 — shift right by 1)

        return ans
```

## Complexity
DP: `bits(i) = bits(i >> 1) + (i & 1)`. Time O(n), space O(n) for the output.

## Notes
_To add._
