# 3090. Maximum Length Substring With Two Occurrences

**Difficulty:** Easy · **Topics:** Hash Table, String, Sliding Window · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-length-substring-with-two-occurrences/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 68.3% | 2026-08-14 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
from collections import defaultdict
class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        max_len = 0
        left = 0
        mp = defaultdict(int)
        for right in range(len(s)):
            mp[s[right]] += 1
            while mp[s[right]] > 2:  # 違規條件
                mp[s[left]] -= 1
                left += 1     # 縮小左側
            max_len = max(max_len, right - left + 1)
        return max_len
```

## Complexity
_To add._

## Notes
_To add._
