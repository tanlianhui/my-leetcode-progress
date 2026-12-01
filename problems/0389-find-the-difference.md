# 389. Find the Difference

**Difficulty:** Easy · **Topics:** Hash Table, Bit Manipulation, Sorting · **Status:** ✅ Solved (sorting and O(n) sum) · XOR version optional
**Link:** https://leetcode.com/problems/find-the-difference/

## Summary
`t` is `s` shuffled plus one extra letter. Return the extra letter.

## Solution: sort and compare
```python
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        s, t = list(s), list(t)
        s.sort()
        t.sort()
        for i, j in zip(s, t):
            if i != j: return j
        return t[-1]
```
`t[-1]` handles the case where the extra letter sorts last. Polish: `sorted(s)` replaces `list` + `.sort()`.

## Complexity
O(n log n) time.

## Solution 2: sum of character codes, O(n)
```python
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        return chr(sum(ord(i) for i in t) - sum(ord(i) for i in s))
```
Every letter of `s` is also in `t`, so the difference of the totals is the extra letter's code.

## Optional: other O(n) ways
- **Count**: what does `Counter(t) - Counter(s)` leave behind?
- **XOR**: `x ^ x == 0`, `x ^ 0 == x`, order doesn't matter. XOR the `ord` of every character in both strings. What's left? (Same trick: LC136.)
