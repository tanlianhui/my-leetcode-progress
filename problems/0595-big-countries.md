# 595. Big Countries

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/big-countries/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 306 ms | 64.5% | 0B | 100.0% | 2025-10-17 | 9 |
<!-- stats:end -->

## Summary
Countries that are big by area or by population.

## Accepted solution
```sql
# Write your MySQL query statement below
select name, population, area from World where area >= 3000000 or population >= 25000000
```

## Complexity
Query: single `WHERE` with `OR`.

## Notes
_To add._
