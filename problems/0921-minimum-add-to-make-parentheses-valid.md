# 921. Minimum Add to Make Parentheses Valid

**Difficulty:** Medium · **Topics:** Greedy, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.1 MB | 83.4% | 2026-10-06 | 2 |
<!-- stats:end -->

## Summary
Return the fewest parentheses to insert so the string becomes valid.

## My attempts

### Attempt 1
```python
class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        opens = to_add = 0
        for i in s:
            if i == "(":
                opens += 1
            elif i == ")":
                opens -= 1
            if opens <= 0:
                to_add += 1
        return to_add + opens
```
What went wrong:
- `<= 0` charged a move for a perfectly matched `"()"` (returned 1, expected 0). Should be `< 0`.
- `opens` never reset after going negative, so a later `(` could "match" a `)` that came before it. `"())("` returned 3, expected 2.

## Final solution
```python
class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        opens = to_add = 0
        for i in s:
            if i == "(":
                opens += 1
            elif i == ")":
                opens -= 1
            if opens < 0:
                to_add += 1
                opens = 0
        return to_add + opens
```

## Complexity
Time O(n), space O(1).

## Notes
- `to_add` = unmatched `)` (each needs a `(` inserted before it).
- `opens` at the end = unmatched `(` (each needs a `)` after it).
- Same clamp idea as `lo` in LC678 Way B.
- Always test the plain valid case `"()"`.
- 49 ms vs 0 ms on LeetCode is server noise for small inputs. Judge by Big-O.

## Claude's review
- The `< 0` check can move inside the `)` branch.
- `i` → `ch`, `elif` → `else` (only two characters exist).
