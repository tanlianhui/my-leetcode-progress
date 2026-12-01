# 678. Valid Parenthesis String

**Difficulty:** Medium · **Topics:** Stack, Greedy, String · **Status:** ✅ Solved (two stacks) · 🟡 Way B (min/max range) unfinished
**Link:** https://leetcode.com/problems/valid-parenthesis-string/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 58.1% | 2026-10-05 | 2 |
<!-- stats:end -->

## Summary
String of `(`, `)` and `*`. Each `*` can be `(`, `)` or empty. Return whether some choice makes the string balanced.

## My attempts

### Attempt 1: counters only
```python
class Solution:
    def checkValidString(self, s: str) -> bool:
        left_ct, star_ct = 0, 0
        for char in s:
            left_ct += 1 if char == "(" else 0
            star_ct += 1 if char == "*" else 0
            if char == ")":
                if left_ct == 0 and star_ct == 0:
                    return False
                elif left_ct:
                    left_ct -= 1
                else:
                    star_ct -= 1
        return True if left_ct <= star_ct else False
```
What went wrong: the final `left_ct <= star_ct` ignores **order**. To close a leftover `(`, the `*` must come after it. Smallest failing case: `"*("` returns True, expected False.

### Along the way (two-stack version)
- Pushed every index onto both stacks instead of only matching characters.
- `x.append(i) if cond` without `else` is a SyntaxError.
- Slicing `lst = lst[:-1]` instead of `lst.pop()` (O(n) copy vs O(1)).
- Final check compared only the top pair and crashed on empty stacks.

## Final solution: two stacks of indices
```python
class Solution:
    def checkValidString(self, s: str) -> bool:
        opens, stars = [], []
        for i, ch in enumerate(s):
            if ch == "(":
                opens.append(i)
            elif ch == "*":
                stars.append(i)
            else:  # ch == ")"
                if not opens and not stars:
                    return False
                elif opens:
                    opens.pop()
                else:
                    stars.pop()

        while opens and stars:
            o = opens.pop()
            st = stars.pop()
            if st < o:  # star comes BEFORE the open → can't close it
                return False
        return False if opens else True
```
Polish: `return not opens`.

## Complexity
Time O(n), space O(n).

## Notes
- Store **indices**, not characters. Position is what decides whether a `*` can close a `(`.
- On `)`, use a real `(` first, a `*` only as fallback.
- Pair leftovers from the top of both stacks: rightmost `(` is hardest to close, so give it the rightmost `*`.
- Leftover `*` are fine (they become empty). Leftover `(` are not.

## To do: Way B, O(1) space
Track `lo` and `hi` = fewest and most possible unmatched `(`.

| char | lo | hi |
|---|---|---|
| `(` | +1 | +1 |
| `)` | −1 | −1 |
| `*` | −1 | +1 |

Still to work out:
- When `hi` drops below 0, what does that mean?
- `lo` can't really be negative. What do you reset it to, and why is that safe?
- At the end, which single condition on `lo` decides the answer?

Test: `"*("` False, `"(*))"` True, `")*"` False, `"(*)"` True.

## Claude's review
- Short-circuit `and` protects `cur.next.val`-style lookups and avoids extra work.
- `True if cond else False` is just `cond`.
