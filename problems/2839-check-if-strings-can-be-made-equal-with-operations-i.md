# 2839. Check if Strings Can be Made Equal With Operations I

**Difficulty:** Easy · **Topics:** String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/check-if-strings-can-be-made-equal-with-operations-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 37.3% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
Can two 4-character strings be made equal by swapping positions two apart?

## Accepted solution
```python
class Solution:
    def canBeEqual(self, s1: str, s2: str) -> bool:
        for i in range(3):
            if s1 == s2:
                return True
            elif s1[0] != s2[0]:
                s1 = s1[2] + s1[1] + s1[0] + s1[3]
            else:
                s1 = s1[0] + s1[3] + s1[2] + s1[1]
        return False
```

## Complexity
Try the swaps. Time O(1), space O(1).

## Notes
_To add._
