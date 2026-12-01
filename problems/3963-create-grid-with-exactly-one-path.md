# 3963. Create Grid With Exactly One Path

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/create-grid-with-exactly-one-path/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 73.1% | 19.3 MB | 18.3% | 2026-10-27 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        return ["."*n] + ["#"*(n-1)+"."] * (m-1)
```

## Complexity
_To add._

## Notes
_To add._
