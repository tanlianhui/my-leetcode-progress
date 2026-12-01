# 1386. Cinema Seat Allocation

**Difficulty:** Medium · **Topics:** Array, Hash Table, Greedy, Bit Manipulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/cinema-seat-allocation/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 55 ms | 38.0% | 23.7 MB | 8.0% | 2026-08-19 | 2 |
<!-- stats:end -->

## Summary
Max number of 4-person families that fit in cinema rows with some seats reserved.

## Accepted solution
```python
from collections import defaultdict
class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: List[List[int]]) -> int:
        reserved_rows = defaultdict(set)
        for row, seat in reservedSeats:
            reserved_rows[row].add(seat)
        result = (n - len(reserved_rows)) * 2  # 無預訂的 row 各貢獻 2
        
        for row, seats in reserved_rows.items():
            left_ok = not (seats & {2,3,4,5})
            right_ok = not (seats & {6,7,8,9})
            center_ok = not (seats & {4,5,6,7})

            if left_ok and right_ok:
                result += 2
            elif left_ok or right_ok or center_ok:
                result += 1
        return result
```

## Complexity
Only rows with reservations are checked against three seat blocks; free rows count 2. Time O(r) for r reservations, space O(r).

## Notes
_To add._
