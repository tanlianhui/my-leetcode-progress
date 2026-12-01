# 2747. Count Zero Request Servers

**Difficulty:** Medium · **Topics:** Sliding Window, Sorting, Hash Table · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-zero-request-servers/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 177 ms | 31.9% | 69.4 MB | 56.0% | 2026-11-06 | 1 |
<!-- stats:end -->

## Summary
For each query time `q`, count servers with no request in `[q - x, q]`.

## First instinct
Grouped logs by time and summed counts over `range(q-x, q+1)` per query. Problems: returned `x * n - logs_sum` (slots, not servers), counted logs instead of distinct servers, and O(Q·x) time.

## Final solution: offline queries + two pointers
```python
from collections import defaultdict

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda log: log[1])
        order = sorted(range(len(queries)), key=lambda i: queries[i])  # sort indices by query value

        res = [0] * len(queries)
        count = defaultdict(int)   # server_id -> its logs inside the window
        active = 0                 # servers with count > 0
        left = right = 0           # window is logs[left:right]

        for idx in order:
            q = queries[idx]

            # grow: bring in logs that have reached q
            while right < len(logs) and logs[right][1] <= q:
                server = logs[right][0]
                if count[server] == 0:
                    active += 1
                count[server] += 1
                right += 1

            # shrink: drop logs older than q - x
            while left < right and logs[left][1] < q-x:
                server = logs[left][0]
                count[server] -= 1
                if count[server] == 0:
                    active -= 1
                left += 1

            res[idx] = n - active

        return res
```

Last bug fixed: the shrink comparison was reversed (`>= q-x`). It must remove logs **before** the window, and a log exactly at `q - x` stays.

Tests:
| n | logs | x | queries | expected |
|---|---|---|---|---|
| 3 | `[[1,3],[2,6],[1,5]]` | 5 | `[10,11]` | `[1,2]` |
| 3 | `[[1,3],[2,6],[1,5]]` | 5 | `[11,10]` | `[2,1]` |
| 2 | `[[1,1],[1,10]]` | 2 | `[3,6,10]` | `[1,2,1]` |

## Notes
- Sort query **indices** by value: `sorted(range(len(queries)), key=lambda i: queries[i])`.
- Count per server, not a set: a server may have several logs in the window.
- Compare **times** (`logs[right][1]`), not pointer positions.
- `server not in count` breaks with `defaultdict` after a count drops to 0; check `count[server] == 0` instead.
- Complexity: O(L log L + Q log Q) to sort, O(L + Q) sweep.
