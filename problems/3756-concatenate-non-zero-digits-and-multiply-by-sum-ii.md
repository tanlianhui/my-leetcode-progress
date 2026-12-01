# 3756. Concatenate Non-Zero Digits and Multiply by Sum II

**Difficulty:** Medium · **Topics:** Math, String, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 593 ms | 23.5% | 56.5 MB | 67.7% | 2026-07-08 | 2 |
<!-- stats:end -->

## Summary
Answer the 3754 operation for many substrings of a digit string (mod 1e9+7).

## Accepted solution
```python
class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        """
        non_zero: 非零數字的值，依序
        positions: 非零數字在 s 中的原始 index，binary search 找區間
        prefix_sum[i]: 前 i 個非零數字的總和，O(1) 算 sum
        P[i]: 前 i 個非零數字拼接成的數字（mod），O(1) 算 x
        pow10[i]: 10^i mod (10^9+7)，計算 x = P[b+1] - P[a] * pow10[b-a+1]
        """
        from bisect import bisect_left, bisect_right

        MOD = 10**9 + 7        
        non_zero = []
        positions = []
        prefix_sum = [0]
        for id in range(len(s)):
            if s[id] != "0":
                non_zero.append(int(s[id]))
                positions.append(id)
                prefix_sum.append(prefix_sum[-1] + int(s[id]))
        
        P = [0]
        for i in range(len(non_zero)):
            P.append((P[-1] * 10 + non_zero[i]) % MOD)        
        pow10 = [1] * (len(non_zero) + 1)
        for i in range(1, len(pow10)):
            pow10[i] = pow10[i-1] * 10 % MOD

        result = []
        for query in queries:
            # 第一個 >= l 的 index
            a = bisect_left(positions, query[0])
            # 最後一個 <= r 的 index
            # bisect_right 回傳的是「插入點」，若所有 positions 都大於 query[1]，它回傳 0，所以 b = 0 - 1 = -1。
            b = bisect_right(positions, query[1]) - 1  
            if a > b:
                # a=1 > b=0 → 區間內沒有非零數字，答案應該是 0
                result.append(0)
                continue
            sum = prefix_sum[b+1] - prefix_sum[a]
            x = (P[b+1] - P[a] * pow10[b-a+1]) % MOD
            result.append((sum * x) % MOD)
        return result
```

## Complexity
Positions of non-zero digits + prefix sums + prefix "number value" with powers of 10; binary search each query's range. Time O(n + q log n), space O(n).

## Notes
_To add._
