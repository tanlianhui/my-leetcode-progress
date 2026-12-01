# 3. Longest Substring Without Repeating Characters

**Difficulty:** Medium · **Topics:** Hash Table, String, Sliding Window · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/longest-substring-without-repeating-characters/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 51 ms | 100.0% | 17.5 MB | 100.0% | 2024-01-17 | 8 |
<!-- stats:end -->

## Summary
Length of the longest substring with no repeated characters.

## Accepted solution
```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        left = 0
        maxLength = 0

        for right in range(len(s)):
            if s[right] not in charSet:
                charSet.add(s[right])
                maxLength = max(maxLength, right-left+1)
            else:
                while s[right] in charSet:
                    charSet.remove(s[left])
                    left += 1
                charSet.add(s[right])
        return maxLength
```

## Complexity
Sliding window with a set. Time O(n): each character enters and leaves the set at most once. Space O(min(n, alphabet)).

## Notes
_To add._
