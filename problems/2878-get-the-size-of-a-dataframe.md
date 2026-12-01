# 2878. Get the Size of a DataFrame

**Difficulty:** Easy · **Topics:** — · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/get-the-size-of-a-dataframe/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Pandas | 554 ms | 5.3% | 60.7 MB | 100.0% | 2024-01-18 | 1 |
<!-- stats:end -->

## Summary
Return the DataFrame's [rows, columns].

## Accepted solution
```python
import pandas as pd

def getDataframeSize(players: pd.DataFrame) -> List[int]:
    return list(players.shape)
```

## Complexity
Pandas: `.shape`.

## Notes
_To add._
