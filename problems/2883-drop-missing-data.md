# 2883. Drop Missing Data

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/drop-missing-data/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 549 ms | 5.2% | 60.6 MB | 100.0% | 2024-01-18 | 2 |
<!-- stats:end -->

## Summary
Drop rows with a missing name.

## Accepted solution
```python
import pandas as pd

def dropMissingData(students: pd.DataFrame) -> pd.DataFrame:
    return students.dropna(subset = 'name')
```

## Complexity
Pandas: `dropna(subset='name')`.

## Notes
_To add._
