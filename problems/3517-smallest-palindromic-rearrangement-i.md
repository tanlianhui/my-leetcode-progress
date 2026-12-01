# 3517. Smallest Palindromic Rearrangement I

**Difficulty:** Medium · **Topics:** String, Sorting, Counting Sort · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/smallest-palindromic-rearrangement-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 268 ms | 55.3% | 20.6 MB | 93.7% | 2026-07-28 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def smallestPalindrome(self, s: str) -> str:
        from collections import defaultdict
        mp = defaultdict(int)
        for i in s:
            mp[i] += 1

        result = ""
        order = list(mp.keys())
        order.sort()
        center = False
        for k in order:
            times = mp[k]//2
            result += k * times
            mp[k] -= 2 * times
            if mp[k] == 1:
                center = k
        return result + center + result[::-1] if center else result + result[::-1]
```

## Complexity
_To add._

## Notes
_To add._
