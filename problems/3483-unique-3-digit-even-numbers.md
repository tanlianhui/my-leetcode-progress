# 3483. Unique 3-Digit Even Numbers

**Difficulty:** Easy · **Topics:** Array, Hash Table, Recursion, Enumeration · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/unique-3-digit-even-numbers/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 11 ms | 90.1% | 19.4 MB | 23.3% | 2026-09-14 | 2 |
<!-- stats:end -->

## Summary
Count distinct 3-digit even numbers formable from the given digits (each used once).

## Accepted solution
```python
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        num_set = set()
        for i in range(len(digits)):
            if digits[i] != 0:
                for j in range(len(digits)):
                    if i != j:
                        for k in range(len(digits)):
                            if k != i and k != j and digits[k] % 2 == 0:
                                num_set.add(100*digits[i]+10*digits[j]+digits[k])
        return len(num_set)
```

## Complexity
Try all ordered triples of positions. Time O(n³), space O(n³) worst case for the set (bounded by 900).

## Notes
_To add._
