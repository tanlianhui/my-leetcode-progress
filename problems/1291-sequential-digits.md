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
All numbers in [low, high] whose digits increase by exactly 1 (e.g. 1234).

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
Generate all 36 such numbers, filter, sort. Time O(1) (fixed candidate set), space O(1).

## Notes
_To add._
