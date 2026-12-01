# 2882. Drop Duplicate Rows

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/drop-duplicate-rows/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 478 ms | 5.0% | 60.5 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Drop rows with duplicate emails, keeping the first.

## Accepted solution
```python
import pandas as pd

def dropDuplicateEmails(customers: pd.DataFrame) -> pd.DataFrame:
    return customers.drop_duplicates(subset=['email'])
```

## Complexity
Pandas: `drop_duplicates(subset=['email'])`.

## Notes
_To add._
