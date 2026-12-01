# 1291. Sequential Digits

**Difficulty:** Medium · **Topics:** Enumeration · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/sequential-digits/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.4 MB | 14.3% | 2026-07-13 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        all_possibilities = []
        max_num = 10**9
        for start in range(1, 9):
            next = start
            num = str(next)
            while int(num) < max_num:
                if next == 9:
                    break
                num += str(next + 1)
                next += 1
                all_possibilities.append(num)

        within_range = []
        for p in all_possibilities:
            if low <= int(p) <= high:
                within_range.append(int(p))
        within_range.sort()
        return within_range
```

## Complexity
_To add._

## Notes
_To add._
