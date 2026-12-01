# 2747. Count Zero Request Servers

**Difficulty:** Medium · **Topics:** Sliding Window, Sorting, Hash Table · **Status:** 🟡 Unfinished (one comparison left)
**Link:** https://leetcode.com/problems/count-zero-request-servers/

## Summary
For each query time `q`, count servers with no request in `[q - x, q]`.

## First instinct
Grouped logs by time and summed counts over `range(q-x, q+1)` per query. Problems: returned `x * n - logs_sum` (slots, not servers), counted logs instead of distinct servers, and O(Q·x) time.

## Latest attempt: offline queries + two pointers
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
            while left < right and logs[left][1] >= q-x:
                server = logs[left][0]
                count[server] -= 1
                if count[server] == 0:
                    active -= 1
                left += 1

            res[idx] = n - active

        return res
```

## To do
- Shrink comparison is reversed: `>=` keeps removing logs that are **inside** the window and stops at the first too-old one. Which comparison means "before the window starts"? A log exactly at `q - x` must stay.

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
