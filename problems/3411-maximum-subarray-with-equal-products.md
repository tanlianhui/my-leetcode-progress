# 3411. Maximum Subarray With Equal Products

**Difficulty:** Easy · **Topics:** Math, Number Theory, Sliding Window · **Status:** 🟡 Unfinished (two small bugs)
**Link:** https://leetcode.com/problems/maximum-subarray-with-equal-products/

## Summary
Longest contiguous subarray where `prod == lcm * gcd`.

## Attempts
1. Kept a running product and skipped elements that shared a factor. That builds a **subsequence**, not a subarray, and assumed "pairwise coprime" was the only way (any pair `a, b` satisfies `a·b = lcm·gcd`).
2. Brute force over slices: typo `lcd`, `gcd(list)` needs unpacking (`gcd(*lst)`), and `nums[i:j]` excluded index `j`.

## Latest attempt: running values
```python
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        ct = 0
        for i in range(len(nums)):
            prod, g, l = 1, 0, 1           # gcd(0, x) == x, lcm(1, x) == x
            for j in range(i, len(nums)):
                prod *= j
                g = gcd(g, nums[j])
                l = lcm(l, nums[j])
                if prod == g * l: ct = max(ct, j-i)
        return ct
```

## To do
- `prod *= j` multiplies by the **index**; `g` and `l` use the value.
- Subarray `i..j` (both inclusive) has how many elements?

Tests: `[2,4]` → 2, `[1,2,1,2,1,1,1]` → 5, `[2,3,4,5,6]` → 3, `[1,2,3,1,4,5,1]` → 5.

## Notes
- **Subarray** = contiguous, in order, nothing skipped. **Subsequence** may skip.
- Identity elements: `prod` starts at 1, `gcd` at 0, `lcm` at 1.
- `from math import gcd, lcm` (`lcm` needs Python 3.9+).
- O(n²) with O(1) updates is fine at n ≤ 100.
