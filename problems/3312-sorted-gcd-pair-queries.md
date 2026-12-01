# 3312. Sorted GCD Pair Queries

**Difficulty:** Hard · **Topics:** Array, Hash Table, Math, Binary Search, Combinatorics, Counting, Number Theory, Prefix Sum, Euclidean Algorithm, Greatest Common Divisor · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/sorted-gcd-pair-queries/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 737 ms | 22.9% | 46.2 MB | 5.1% | 2026-07-17 | 4 |
<!-- stats:end -->

## Summary
Answer queries for the k-th value in the sorted list of all pairwise GCDs.

## Accepted solution
```python
from collections import defaultdict
from bisect import bisect_right
class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
        # 設 cnt[g] = nums 裡是 g 的倍數的元素個數，則「GCD 是 g 的倍數的 pair 數」= cnt[g] * (cnt[g]-1) / 2。
        # 但這包含了 GCD 是 2g, 3g... 的 pair，所以不是「恰好 GCD = g」的數量。

        # f[g] = GCD 恰好等於 g 的 pair 數
        # C[g] = GCD 是 g 的倍數的 pair 數（你剛剛算的）
        # C[g] = f[g] + f[2g] + f[3g] + ...
        # 所以：
        # f[g] = C[g] - f[2g] - f[3g] - ...
        # 從大到小計算 f[g] 的遞推公式。
        C, f = defaultdict(int), defaultdict(int)
        freq = [0] * (max(nums) + 1)
        for num in nums: 
            freq[num] += 1

        for g in range(1, max(nums) + 1):
            n = sum(freq[g::g])
            C[g] = n*(n-1)//2

        max_val = max(nums)
        for g in range(max_val, 0, -1):
            f[g] = C[g]
            for multiple in range(2*g, max_val+1, g):
                f[g] -= f[multiple]

        prefix = []  # (累積 pair 數, g 值)
        total = 0
        for g in range(1, max_val + 1):
            total += f[g]
            prefix.append(total)

        # prefix 是 0-indexed，但 g 從 1 開始。
        return [bisect_right(prefix, i)+1 for i in queries]
```

## Complexity
Count pairs divisible by g, subtract multiples (inclusion–exclusion from the top), prefix sums, then binary search per query. Time O(M log M + q log M), space O(M), M = max value.

## Notes
_To add._
