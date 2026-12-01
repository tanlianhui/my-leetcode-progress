# 2884. Modify Columns

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/modify-columns/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 606 ms | 5.2% | 60.6 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Double every salary.

## Accepted solution
```python
import pandas as pd

def modifySalaryColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees['salary'] *= 2
    return employees
```

## Complexity
Pandas: in-place column update.

## Notes
_To add._
