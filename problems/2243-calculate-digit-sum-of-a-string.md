# 2243. Calculate Digit Sum of a String

**Difficulty:** Easy · **Topics:** String, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/calculate-digit-sum-of-a-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 67.4% | 2026-11-16 | 1 |
<!-- stats:end -->

## Summary
Repeatedly replace each k-sized group of digits by its digit sum until length ≤ k.

## Accepted solution
```python
class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            temp = ""
            for i in range(0, len(s), k):
                temp += str(sum(int(d) for d in s[i:i+k]))
            s = temp
        return s
```

## Complexity
Each round shrinks the string. Time O(n) per round, O(n log n)-ish total; space O(n).

## Notes
_To add._
