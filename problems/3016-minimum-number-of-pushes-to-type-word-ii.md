# 3016. Minimum Number of Pushes to Type Word II

**Difficulty:** Medium · **Topics:** Hash Table, String, Greedy, Sorting, Counting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 155 ms | 55.3% | 19.8 MB | 86.3% | 2026-07-31 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def minimumPushes(self, word: str) -> int:
        ord_a = ord("a")
        ct = [0] * 26
        times = [1]*8 + [2]*8 + [3]*8 + [4]*2
        for char in word:
            ct[ord(char) - ord_a] += 1
        ct.sort(reverse=True)

        total = 0
        for i in range(len(ct)):
            total += ct[i] * times[i]
        return total
```

## Complexity
_To add._

## Notes
_To add._
