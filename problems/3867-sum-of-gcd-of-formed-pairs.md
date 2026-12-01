# 3867. Sum of GCD of Formed Pairs

**Difficulty:** Medium · **Topics:** Array, Math, Two Pointers, Sorting, Simulation, Number Theory · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/sum-of-gcd-of-formed-pairs/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 179 ms | 81.3% | 37.7 MB | 5.8% | 2026-07-16 | 2 |
<!-- stats:end -->

## Summary
Sum of GCDs of pairs formed from sorted prefix-GCD values (smallest with largest).

## Accepted solution
```python
class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        prefixGcd = [0] * len(nums)
        max_for_now = 0
        for i in range(len(nums)):
            max_for_now = nums[i] if nums[i] > max_for_now else max_for_now
            prefixGcd[i] = gcd(nums[i], max_for_now)
        prefixGcd.sort()
        
        pairedGcds = []
        left, right = 0, len(prefixGcd) - 1
        while left < right:
            pairedGcds.append(gcd(prefixGcd[left], prefixGcd[right]))
            left += 1
            right -= 1
        return sum(pairedGcds)
```

## Complexity
Prefix GCD with the running max, sort, pair from both ends. Time O(n log n), space O(n).

## Notes
_To add._
