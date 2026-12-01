# 3653. XOR After Range Multiplication Queries I

**Difficulty:** Medium · **Topics:** Array, Divide and Conquer, Simulation, Prefix Sum · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/xor-after-range-multiplication-queries-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1574 ms | 62.5% | 20 MB | 41.7% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
Apply range-with-step multiply queries, then XOR all values.

## Accepted solution
```python
class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        for query in queries:
            for idx in range(query[0], query[1]+1, query[2]):
                nums[idx] = (nums[idx] * query[3]) % (10**9 + 7)
        
        res = 0
        for num in nums:
            res = res ^ num

        return res
```

## Complexity
Direct simulation. Time O(q · n / step) worst case, space O(1).

## Notes
_To add._
