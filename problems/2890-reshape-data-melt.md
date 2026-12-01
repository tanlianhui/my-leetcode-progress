# 2890. Reshape Data: Melt

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/reshape-data-melt/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 702 ms | 5.0% | 60.6 MB | 100.0% | 2024-01-18 | 2 |
<!-- stats:end -->

## Summary
Unpivot quarterly sales columns into rows.

## Accepted solution
```python
import pandas as pd

def meltTable(report: pd.DataFrame) -> pd.DataFrame:
    return report.melt(id_vars=['product'], value_vars=['quarter_1','quarter_2','quarter_3','quarter_4'],var_name='quarter', value_name='sales')
```

## Complexity
Pandas: `melt(id_vars, value_vars, var_name, value_name)`.

## Notes
_To add._
