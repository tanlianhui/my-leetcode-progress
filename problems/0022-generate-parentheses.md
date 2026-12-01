# 22. Generate Parentheses

**Difficulty:** Medium · **Topics:** Backtracking, String · **Status:** ✅ Solved (final code written by Claude on request)
**Link:** https://leetcode.com/problems/generate-parentheses/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.4 MB | 64.8% | 2026-10-05 | 1 |
<!-- stats:end -->

## Summary
Given `n`, return every well-formed string made of `n` pairs of parentheses.

## My attempts

### Attempt 1: grow size `n` from size `n-1` by inserting `(` and `)`
```python
mp = {}
mp[1] = ['()']
for i in range(2, 9):
    temp = []
    for comb in mp[i-1]:
        temp_comb = comb
        for l in range(len(temp_comb)):
            temp_comb = temp_comb[:l] + "(" + temp_comb[l:]
            for r in range(l+1, len(temp_comb)):
                temp_comb = temp_comb[:r] + ")" + temp_comb[r:]
                temp.append(temp_comb)
                temp_comb = comb
    mp[i] = list(set(temp))
```
What went wrong:
- `temp_comb` was shared across loops. Resetting it inside the `r` loop wiped the inserted `(`, giving odd-length strings like `"())"`.
- Range bounds skipped some positions (e.g. `)` at the very end).
- `print` inside the hot loop.
- `set()` hid a lot of duplicate generation.

## Final solution: two counters (backtracking)
```python
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def build(cur: str, open_: int, close: int):
            if len(cur) == 2 * n:          # used all n pairs
                res.append(cur)
                return
            if open_ < n:                  # still have '(' left to place
                build(cur + "(", open_ + 1, close)
            if close < open_:              # an unmatched '(' exists
                build(cur + ")", open_, close + 1)

        build("", 0, 0)
        return res
```

## Complexity
Time about O(Catalan(n) · n). Space O(n) recursion depth, plus the output.

## Notes
- Rule for adding `)`: **`close < open`**, not just "some `(` came before". `"())"` has a `(` before the last `)` and is still invalid.
- Pruning at each step means no duplicates, no final validity check, no `set`.
- Insight for the insertion approach: every valid string of size n has an adjacent `"()"`. Remove it and you get a valid string of size n−1. So inserting `"()"` alone is enough.
- Check counts against Catalan numbers: 1, 2, 5, 14, 42, 132, 429, 1430.

## Claude's review
- Rebuild each candidate from `comb` per `(l, r)` pair instead of patching one shared variable.
- Building left to right with two counters never creates invalid strings, so no filtering is needed.
