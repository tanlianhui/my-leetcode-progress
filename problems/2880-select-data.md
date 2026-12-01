# 2880. Select Data

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/select-data/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 626 ms | 5.1% | 60.5 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
import pandas as pd

def selectData(students: pd.DataFrame) -> pd.DataFrame:
    return students.loc[students['student_id'] == 101].filter(['name', 'age'])
```

## Complexity
_To add._

## Notes
_To add._
