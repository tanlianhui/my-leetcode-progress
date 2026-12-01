# 2879. Display the First Three Rows

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/display-the-first-three-rows/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 590 ms | 5.3% | 58.9 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
First three rows of a DataFrame.

## Accepted solution
```python
import pandas as pd

def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees[:3]
```

## Complexity
Pandas: slicing `[:3]` (or `.head(3)`).

## Notes
_To add._
