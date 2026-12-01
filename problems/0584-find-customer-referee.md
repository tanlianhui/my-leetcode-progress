# 584. Find Customer Referee

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-customer-referee/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 462 ms | 82.2% | 0B | 100.0% | 2025-10-17 | 11 |
<!-- stats:end -->

## Summary
Customers not referred by customer 2.

## Accepted solution
```sql
select name from Customer where referee_id != 2 or referee_id is null
```

## Complexity
Query: filter `!= 2 OR IS NULL` (NULL fails `!=` on its own).

## Notes
_To add._
