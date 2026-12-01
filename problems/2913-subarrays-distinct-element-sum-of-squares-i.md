# 2913. Subarrays Distinct Element Sum of Squares I

**Difficulty:** Easy · **Topics:** Array, Hash Table, Binary Indexed Tree, Segment Tree · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 111 ms | 21.5% | 19.2 MB | 28.3% | 2026-10-16 | 1 |
<!-- stats:end -->

## Summary
Sum over all subarrays of (number of distinct values)².

## Accepted solution
```python
class Solution:
    def sumCounts(self, nums: List[int]) -> int:
       total = 0
       for i in range(len(nums)):
           for j in range(i, len(nums)):
               total += len(set(nums[i:j+1]))**2
       return total
```

## Complexity
Builds a set per subarray. Time O(n³), space O(n); n ≤ 100 so it passes.

## Notes
_To add._
