# 1189. Maximum Number of Balloons

**Difficulty:** Easy · **Topics:** Hash Table, String, Counting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-number-of-balloons/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 3 ms | 41.0% | 19.4 MB | 17.8% | 2026-06-22 | 2 |
<!-- stats:end -->

## Summary
How many times can "balloon" be spelled from the letters of a text?

## Accepted solution
```python
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        mp = {
            "b": 0,
            "a": 0,
            "l": 0,
            "o": 0,
            "n": 0,
        }
        for letter in text:
            if letter in mp:
                mp[letter] += 1
        return min(
            mp.get("b",0),
            mp.get("a",0),
            mp.get("l",0)//2,
            mp.get("o",0)//2,
            mp.get("n",0),
        )
```

## Complexity
Count the five letters; `l` and `o` need two each. Time O(n), space O(1).

## Notes
_To add._
