# 3614. Process String with Special Operations II

**Difficulty:** Hard · **Topics:** String, Simulation · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/process-string-with-special-operations-ii/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 314 ms | 89.4% | 20.6 MB | 61.3% | 2026-06-17 | 3 |
<!-- stats:end -->

## Summary
Same operations as 3612, but return only the k-th character of a possibly huge result.

## Accepted solution
```python
class Solution:
    def processStr(self, s: str, k: int) -> str:
        # simulate forward but only track the length after each operation (not the actual string) — O(n)
        final_len = 0
        for letter in s:
            if letter=="*": final_len = max(final_len - 1, 0) # if removed till zero, the length won't go negative
            elif letter=="#": final_len *= 2
            elif letter=="%": pass
            else: final_len += 1
        if k >= final_len: return "."

        # walk backwards through s, and at each step figure out "given I want position k in the output of this step, what position did I need in the previous step?"

        # For each operation in reverse:
        # - * → the string was one shorter, so k maps to same k (but length was len+1)
        # - # → string was duplicated, so k maps to k % (len//2)
        # - % → string was reversed, so k maps to len-1-k
        # - letter → if k == len-1 you found your answer, else k unchanged

        # throughout the process backwards, how the final_len was changed during the symbols iterate
        alphabets = ""
        for letter in s[::-1]:
            if letter=="*": final_len += 1
            elif letter=="#": 
                final_len = final_len // 2
                k = k % final_len
            elif letter=="%": 
                k = final_len - 1 - k # string is zero-indexed, so off by 1
            else: 
                # If k == final_len - 1 → this letter is the answer, return it immediately. Otherwise, just undo the append: final_len -= 1 and continue.
                if k == final_len - 1: return letter
                final_len -= 1 # forward adds on an alphabet, no big deal
```

## Complexity
Track only lengths forward, then walk the operations backwards mapping k. Time O(n), space O(1).

## Notes
_To add._
