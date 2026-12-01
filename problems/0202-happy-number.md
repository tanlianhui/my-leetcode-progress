# 202. Happy Number

**Difficulty:** Easy · **Topics:** Hash Set, Math, Two Pointers · **Status:** ✅ Solved (set and Floyd)
**Link:** https://leetcode.com/problems/happy-number/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 38.7% | 2026-11-03 | 7 |
<!-- stats:end -->

## Summary
Repeatedly replace a number with the sum of the squares of its digits. Happy if it reaches 1, not happy if it cycles.

## Solution 1: set of seen numbers
```python
class Solution:
    def isHappy(self, n: int) -> bool:
        s = set()
        while True:
            if n == 1: return True
            if n in s: return False
            s.add(n)
            digit_square_sum, num = 0, n
            while num:
                digit_square_sum += (num % 10) ** 2
                num //= 10
            n = digit_square_sum
```

## Solution 2: Floyd's cycle detection (O(1) space)
```python
class Solution:
    def isHappy(self, n: int) -> bool:
        def digit_square_sum(x: int):
            total, num = 0, x
            while num:
                total += (num % 10) ** 2
                num //= 10
            return total

        slow, fast = n, digit_square_sum(n)
        while slow != fast:
            slow = digit_square_sum(slow)
            fast = digit_square_sum(digit_square_sum(fast))
        return slow == 1
```

## Mistakes along the way
- Pointers recomputed from `n` each round, so they never moved (infinite loop).
- `return False` after the loop broke `n = 1` (1 is a cycle of length 1).
- Typo `** (num % 10)` (digit to the power of itself) instead of `** 2`.

## Complexity
| | set | Floyd |
|---|---|---|
| time | fewer steps | ~3× the digit sums |
| space | O(cycle length) | O(1) |

## Notes
- Floyd: `slow` moves 1 step, `fast` moves 2. If there's a cycle, they meet. Then ask: did they meet at 1?
- Every unhappy number ends in the cycle `4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4`.
- 0 ms vs 1 ms is noise. The set version is slightly faster in time; Floyd trades time for space.
- Same pattern: LC141/142 (linked list cycle), LC287.
- `d * d` is a bit faster than `d ** 2`.
