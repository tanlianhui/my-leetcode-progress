# 1927. Sum Game

**Difficulty:** Medium · **Topics:** Math, String, Greedy, Game Theory · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/sum-game/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 35 ms | 96.1% | 20.1 MB | 6.8% | 2026-08-31 | 3 |
<!-- stats:end -->

## Summary
Two players fill `?` digits; can Alice keep the two halves' sums unequal?

## Accepted solution
```python
class Solution:
    def sumGame(self, num: str) -> bool:
        d = len(num)//2
        l = sum([int(i) for i in num[0:d] if i.isdigit()])
        l_qs = num[0:d].count("?")
        r = sum([int(i) for i in num[d:] if i.isdigit()])
        r_qs = num[d:].count("?")
        print(l,r,l_qs,r_qs)
        # zero "?"
        if l_qs + r_qs == 0 and l == r: return False
        # odd number of "?"
        if (l_qs - r_qs) % 2 != 0:
            # last decision by Alice
            return True
        # even number of "?"
        else:
            # Bob 的最優策略是：每當 Alice 在某一側放 x，Bob 在另一側放 (9-x)。這樣每對 '?' 貢獻 9 到總和，讓兩側維持平衡。
            # 所以每個 '?' 對 Bob 來說的「期望貢獻」是 4.5。
            # Bob 能贏的條件：兩側加上所有 '?' 的期望值後相等：l + l_qs * 4.5 == r + r_qs * 4.5
            # --> 2*l + 9*l_qs == 2*r + 9*r_qs
            return 2*l + 9*l_qs != 2*r + 9*r_qs
```

## Complexity
Parity and sum argument on digits and `?` counts. Time O(n), space O(n). Leftover `print`.

## Notes
_To add._
