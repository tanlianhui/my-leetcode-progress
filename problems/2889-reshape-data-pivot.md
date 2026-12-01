# 2889. Reshape Data: Pivot

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reshape-data-pivot/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 659 ms | 5.2% | 61.6 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Pivot temperatures: months as rows, cities as columns.

## Accepted solution
```python
import pandas as pd

def pivotTable(weather: pd.DataFrame) -> pd.DataFrame:
    return weather.pivot(index='month', columns='city', values='temperature')
```

## Complexity
Pandas: `pivot(index, columns, values)`.

## Notes
_To add._
