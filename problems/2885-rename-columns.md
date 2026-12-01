# 2885. Rename Columns

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/rename-columns/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 575 ms | 5.1% | 60.5 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Rename columns.

## Accepted solution
```python
import pandas as pd

def renameColumns(students: pd.DataFrame) -> pd.DataFrame:
    students = students.rename(columns = {'id':'student_id',
    'first':'first_name',
    'last':'last_name',
    'age':'age_in_years'})

    return students
```

## Complexity
Pandas: `rename(columns={...})`.

## Notes
_To add._
