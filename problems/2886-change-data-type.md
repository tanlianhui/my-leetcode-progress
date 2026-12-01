# 2886. Change Data Type

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/change-data-type/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 433 ms | 5.2% | 60.9 MB | 100.0% | 2024-01-18 | 3 |
<!-- stats:end -->

## Summary
Convert the `grade` column to integers.

## Accepted solution
```python
import pandas as pd

def changeDatatype(students: pd.DataFrame) -> pd.DataFrame:
    students['grade'] = students['grade'].astype('int')
    return students
```

## Complexity
Pandas: `astype('int')`.

## Notes
_To add._
