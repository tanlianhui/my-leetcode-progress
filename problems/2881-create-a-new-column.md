# 2881. Create a New Column

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/create-a-new-column/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 524 ms | 5.1% | 60.1 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Add a `bonus` column equal to twice the salary.

## Accepted solution
```python
import pandas as pd

def createBonusColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees['bonus'] = employees['salary']*2
    return employees
```

## Complexity
Pandas: vectorised column arithmetic.

## Notes
_To add._
