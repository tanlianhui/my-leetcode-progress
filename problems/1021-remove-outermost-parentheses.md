# 1021. Remove Outermost Parentheses

**Difficulty:** Easy · **Topics:** Stack, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/remove-outermost-parentheses/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 82.1% | 19.1 MB | 97.8% | 2026-10-08 | 5 |
<!-- stats:end -->

## Summary
Split a valid parentheses string into its primitive parts and strip the outer pair from each.

## My attempts

### Attempt 1: depth list, then remove outer indices
```python
class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ct = 0
        res = [0]
        for i in range(len(s)):
            if s[i] == "(": ct += 1
            if s[i] == ")": ct -= 1
            res.append(ct)

        final = [i for i in range(len(res)+1)]
        for i in range(len(res)):
            if res[i] == 0:
                final.remove(i)
                final.remove(i+1)
        return "".join([s[i-1] for i in final])
```
Passed, but `list.remove()` in a loop is O(n²), plus three passes and confusing off-by-one indexing.

## Final solution: one pass, one counter
```python
class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ct = 0
        res = ""
        for ch in s:
            if ch == ")": ct -= 1
            if ct != 0: res += ch
            if ch == "(": ct += 1
        return res
```

## Complexity
Time O(n), space O(n) for the output.

## Notes
- Decrement **before** the check and increment **after**, so one condition (`ct != 0`) skips both outermost `(` and outermost `)`.
- `list.remove(x)` searches and shifts: O(n) per call.

## Claude's review
- Use a list + `"".join(...)` instead of `res += ch` to guarantee linear time.
- `ct > 0` reads slightly clearer than `ct != 0`.
