# 3014. Minimum Number of Pushes to Type Word I

**Difficulty:** Easy · **Topics:** Math, String, Greedy · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 8.1% | 2026-07-30 | 3 |
<!-- stats:end -->

## Summary
Min key presses to type a word of distinct letters with 8 remappable keys.

## Accepted solution
```python
class Solution:
    def minimumPushes(self, word: str) -> int:
        if len(word) < 8:
            return len(word)
        elif len(word) < 16:
            return 8 + len(word) % 8 * 2
        elif len(word) < 24:
            return 24 + len(word) % 8 * 3
        else:
            return 48 + len(word) % 8 * 4
```

## Complexity
Formula by length bracket (8 letters per press level). Time O(1), space O(1).

## Notes
_To add._
