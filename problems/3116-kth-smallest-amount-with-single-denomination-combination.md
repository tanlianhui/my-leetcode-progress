# 3116. Kth Smallest Amount With Single Denomination Combination

**Difficulty:** Hard · **Topics:** Array, Math, Binary Search, Bit Manipulation, Combinatorics, Number Theory · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/kth-smallest-amount-with-single-denomination-combination/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 466 ms | 26.9% | 19.3 MB | 75.2% | 2026-08-21 | 4 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
from math import lcm
from itertools import combinations

class Solution:
    def findKthSmallest(self, coins: List[int], k: int) -> int:
        def count(x: int):
            # inclusion-excusion of denominators
            total = 0
            for i in range(1, len(coins)+1):
                positivity = -1 if i%2== 0 else 1
                for c in combinations(coins, i):
                    # count 裡算的是 lcm 的倍數個數
                    # math.lcm 在 Python 3.9+ 支援多個參數，直接 lcm(*c) 即可
                    total += (x // lcm(*c)) * positivity
            return total

        # binary search
        lo, hi = 1, k*min(coins)
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
```

## Complexity
_To add._

## Notes
_To add._
