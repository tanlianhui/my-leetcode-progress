# 367. Valid Perfect Square

**Difficulty:** Easy · **Topics:** Binary Search, Math · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/valid-perfect-square/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 25.3% | 19.3 MB | 7.7% | 2026-11-04 | 4 |
<!-- stats:end -->

## Summary
Is `num` a perfect square? No `sqrt`.

## Solution 1: linear, O(√n)
```python
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        r = 0
        while r * r <= num:
            if r * r == num: return True
            r += 1
        return False
```

## Failed attempt: binary search with mixed bounds
```python
l, r = 0, num // 2
while l < r:
    mid = (l + r) // 2
    if mid * mid > num:
        r = mid
    elif mid * mid < num:
        l = mid
    else:
        return True
```
- `l = mid` loops forever when `r == l + 1`.
- No `return False` after the loop.
- `num = 1`: upper bound `0` misses the answer.
- `l < r` with an inclusive `r` never tests `r`.

## Solution 2: binary search, O(log n)
```python
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l, r = 0, num // 2 + 1
        while l <= r:
            mid = (l + r) // 2
            sq = mid * mid
            if sq > num:
                r = mid - 1
            elif sq < num:
                l = mid + 1
            else:
                return True
        return False
```

## Notes
| style | loop | too small | too big | `r` means |
|---|---|---|---|---|
| inclusive | `l <= r` | `l = mid + 1` | `r = mid - 1` | can be the answer |
| half-open | `l < r` | `l = mid + 1` | `r = mid` | just past the answer |
- Pick one style and stay consistent.
- Other ways: Newton's method; sums of consecutive odd numbers.
- Same template: LC69, LC35, LC704.
