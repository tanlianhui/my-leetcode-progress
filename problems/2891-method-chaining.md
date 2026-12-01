# 2891. Method Chaining

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/method-chaining/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 660 ms | 5.0% | 61.3 MB | 100.0% | 2024-01-18 | 2 |
<!-- stats:end -->

## Summary
Names of animals over 100 kg, heaviest first.

## Accepted solution
```python
import pandas as pd

def findHeavyAnimals(animals: pd.DataFrame) -> pd.DataFrame:
    return animals[animals['weight'] > 100].sort_values(by = 'weight', ascending = False)[['name']]
```

## Complexity
Pandas: filter → `sort_values` → column selection in one chain.

## Notes
_To add._
