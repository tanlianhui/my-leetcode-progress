# 2840. Check if Strings Can be Made Equal With Operations II

**Difficulty:** Medium · **Topics:** Hash Table, String, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/check-if-strings-can-be-made-equal-with-operations-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 123 ms | 54.9% | 21.4 MB | 18.1% | 2026-06-15 | 2 |
<!-- stats:end -->

## Summary
Can two strings be made equal by swapping characters at same-parity positions?

## Accepted solution
```python
class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:
        s1_even = list(s1[0::2])
        s1_even.sort()
        s2_even = list(s2[0::2])
        s2_even.sort()
        s1_odd = list(s1[1::2])
        s1_odd.sort()
        s2_odd = list(s2[1::2])
        s2_odd.sort()

        if s1_even == s2_even and s1_odd == s2_odd:
            return True
        return False
```

## Complexity
Compare sorted even- and odd-index characters. Time O(n log n), space O(n).

## Notes
_To add._
