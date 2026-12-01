# 2888. Reshape Data: Concatenate

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reshape-data-concatenate/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 608 ms | 5.1% | 60.8 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```python
import pandas as pd

def concatenateTables(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
    return pd.concat([df1,df2])
```

## Complexity
_To add._

## Notes
_To add._
