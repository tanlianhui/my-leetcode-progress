# 2996. Smallest Missing Integer Greater Than Sequential Prefix Sum

**Difficulty:** Easy · **Topics:** Array, Hash Table, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/smallest-missing-integer-greater-than-sequential-prefix-sum/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 9.5% | 2026-08-11 | 1 |
<!-- stats:end -->

## Summary
Smallest missing integer ≥ the sum of the longest sequential prefix.

## Accepted solution
```python
class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        seq = [nums[0]]
        for i in range(1, len(nums)):
            if nums[i] == seq[-1] + 1:
                seq.append(nums[i])
            else:
                break
        seq_sum = sum(seq)
        while True:
            if seq_sum not in nums:
                return seq_sum
            else:
                seq_sum += 1
```

## Complexity
`not in nums` is a list scan per step: time O(n²) worst case, space O(n). A set would make lookups O(1).

## Notes
_To add._
