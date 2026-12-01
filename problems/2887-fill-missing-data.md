# 2887. Fill Missing Data

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/fill-missing-data/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 507 ms | 5.0% | 60.1 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Fill missing quantities with 0.

## Accepted solution
```python
import pandas as pd

def fillMissingValues(products: pd.DataFrame) -> pd.DataFrame:
    products['quantity'] = products['quantity'].fillna(0)
    return products
```

## Complexity
Pandas: `fillna(0)` on one column.

## Notes
_To add._
