# 190. Reverse Bits

**Difficulty:** Easy · **Topics:** Bit Manipulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reverse-bits/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 86.1% | 2026-11-03 | 5 |
<!-- stats:end -->

## Summary
Reverse the bits of a 32-bit integer.

## My attempts

### Attempt 1
```python
class Solution:
    def reverseBits(self, n: int) -> int:
        for _ in range(32):
            n = n << 1
            r = r >> 1 | (n & 1)
        return int(r, base = 2)
```
Problems: `r` never initialized, shift directions swapped, `n` shifted before its bit was read (always reads 0), `int(r, base=2)` needs a string.

## Final solution
```python
class Solution:
    def reverseBits(self, n: int) -> int:
        r = 0
        for _ in range(32):
            r = r << 1 | (n & 1)
            n = n >> 1
        return r
```

## Complexity
Time O(32) = O(1), space O(1).

## Notes
| op | meaning |
|---|---|
| `n & 1` | lowest bit |
| `n >> 1` | drop lowest bit |
| `r << 1` | make room at the bottom |
| `r \| b` | set bottom bit |
- Like reversing decimal digits: read with `% 10`, drop with `// 10`, build with `r * 10 + d`.
- Loop exactly 32 times. `while n:` would skip leading zeros, which become trailing zeros.
- String way: `f"{n:032b}"[::-1]` then `int(s, 2)`. Padding to 32 is required.
- Follow-ups: byte lookup table; divide-and-conquer masks like `0x55555555`.
