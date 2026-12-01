# 1674. Minimum Moves to Make Array Complementary

**Difficulty:** Medium · **Topics:** Array, Hash Table, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-moves-to-make-array-complementary/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 231 ms | 19.5% | 35 MB | 6.4% | 2026-06-26 | 1 |
<!-- stats:end -->

## Summary
Fewest changes so every mirrored pair sums to the same value.

## Accepted solution
```python
class Solution:
    def minMoves(self, nums: List[int], limit: int) -> int:
        # modify 0 time: 
        # x = a + b

        # modify 1 time:
        # 只改 a -> 1 <= a = x-b <= limit -> 1+b <= x <= limit+b -> 聯集 min(a,b)+1 <= x <= max(a,b)+limit
        
        # modify 2 times
        # x 太大的情況: x>limit+a AND x>limit+b -> x>max(a,b)+limit
        # x 也可能太小: a+1>x AND b+1>x -> x<min(a,b)+1

        # x 的範圍是 [2, 2*limit]，對每個 pair 都有上面這個分析。
        # 暴力做法：對每個 x 從 2 到 2*limit，把所有 pair 的修改次數加總，找最小值。時間複雜度是 O(limit*n)

        # difference array
        # 全域加 2：delta[2] += 2, delta[2*limit+1] -= 2
        # 在 [lo+1, hi+limit] 減 1：???
        # 在 x=a+b 再減 1：???

        delta = [0] * (2*limit+2)    
        for a, b in zip(nums[:len(nums)//2:], nums[len(nums)//2:][::-1]):
            delta[2] += 2
            delta[2*limit+1] -= 2
            delta[min(a,b) + 1] -= 1
            delta[max(a,b) + limit + 1] += 1
            delta[a+b] -= 1
            delta[a+b+1] += 1

        # prefix sum + 找最小值
        for i in range(1, len(delta)):
            delta[i] += delta[i-1]
        return min(delta[2:2*limit+1]) # 只找 [2, 2*limit] 的最小值。delta[0] 和 delta[1] 沒有意義，結尾也要限制
```

## Complexity
Difference array over possible target sums, then prefix sum. Time O(n + limit), space O(limit).

## Notes
_To add._
