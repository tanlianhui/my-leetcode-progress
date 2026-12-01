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
_To add, in my own words._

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
_To add._

## Notes
_To add._
