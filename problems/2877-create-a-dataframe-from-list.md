# 2877. Create a DataFrame from List

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/create-a-dataframe-from-list/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 501 ms | 5.1% | 60.1 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Build a DataFrame from a list of rows with given column names.

## Accepted solution
```python
import pandas as pd

def createDataframe(student_data: List[List[int]]) -> pd.DataFrame:
    return pd.DataFrame(student_data, columns = ["student_id", "age"])
```

## Complexity
Pandas: `pd.DataFrame(data, columns=...)`.

## Notes
_To add._
