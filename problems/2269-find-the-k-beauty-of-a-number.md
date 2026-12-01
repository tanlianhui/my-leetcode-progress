# 2269. Find the K-Beauty of a Number

**Difficulty:** Easy · **Topics:** Math, String, Sliding Window · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-the-k-beauty-of-a-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 35.2% | 2026-06-11 | 2 |
<!-- stats:end -->

## Summary
Count length-k substrings of a number that divide it (k-beauty).

## Accepted solution
```python
class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        num_str = str(num)
        ct = 0
        for left in range(len(num_str)-k+1):
            denominator = int(num_str[left:left+k])
            print(denominator)
            if denominator == 0:
                continue
            if num % denominator == 0: # dividable
                ct += 1
        return ct
```

## Complexity
Sliding over the digit string. Time O(d·k), space O(d). Leftover `print`.

## Notes
_To add._
