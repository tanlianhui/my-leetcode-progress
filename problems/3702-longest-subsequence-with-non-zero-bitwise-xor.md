# 3702. Longest Subsequence With Non-Zero Bitwise XOR

**Difficulty:** Medium · **Topics:** Array, Bit Manipulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/longest-subsequence-with-non-zero-bitwise-xor/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 23 ms | 91.5% | 33.2 MB | 76.7% | 2026-08-18 | 1 |
<!-- stats:end -->

## Summary
Longest subsequence with non-zero XOR.

## Accepted solution
```python
class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        if not any(nums): return 0
        whole_array_xor = 0
        for i in nums:
            whole_array_xor ^= i
        return len(nums) if whole_array_xor != 0 else len(nums)-1
```

## Complexity
All zeros → 0; else whole array if its XOR ≠ 0, otherwise drop one element. Time O(n), space O(1).

## Notes
_To add._
