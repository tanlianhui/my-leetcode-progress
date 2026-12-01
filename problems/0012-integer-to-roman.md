# 12. Integer to Roman

**Difficulty:** Medium · **Topics:** Hash Table, Math, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/integer-to-roman/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 7 ms | 55.6% | 19.2 MB | 41.0% | 2026-09-16 | 2 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
mp = {
    0: "",
    1: "I",
    2: "II",
    3: "III",
    4: "IV",
    5: "V",
    6: "VI",
    7: "VII",
    8: "VIII",
    9: "IX",
    10: "X",
    20: "XX",
    30: "XXX",
    40: "XL",
    50: "L",
    60: "LX",
    70: "LXX",
    80: "LXXX",
    90: "XC",
    100: "C",
    200: "CC",
    300: "CCC",
    400: "CD",
    500: "D",
    600: "DC",
    700: "DCC",
    800: "DCCC",
    900: "CM",
    1000: "M",
    2000: "MM",
    3000: "MMM"
}
class Solution:
    def intToRoman(self, num: int) -> str:
        ls = []
        ct = 0
        while num:
            ls.append((num % 10) * (10 ** ct))
            num //= 10
            ct += 1
        res = ""
        for i in ls[::-1]:
            res += mp.get(i)
        return res
```

## Complexity
_To add._

## Notes
_To add._
