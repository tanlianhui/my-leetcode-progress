# 197. Rising Temperature

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/rising-temperature/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 478 ms | 71.9% | 0B | 100.0% | 2025-10-17 | 2 |
<!-- stats:end -->

## Summary
Find days warmer than the previous calendar day.

## Accepted solution
```sql
# Write your MySQL query statement below
select w1.id
from Weather W1
join Weather W2
ON datediff(W1.recorddate, W2.recordDate) = 1
where W1.temperature > W2.temperature
```

## Complexity
Query: self-join on `DATEDIFF = 1`, then compare temperatures.

## Notes
_To add._
