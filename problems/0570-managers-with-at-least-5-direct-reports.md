# 570. Managers with at Least 5 Direct Reports

**Difficulty:** Medium · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/managers-with-at-least-5-direct-reports/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 313 ms | 91.1% | 0B | 100.0% | 2025-10-17 | 1 |
<!-- stats:end -->

## Summary
Managers with at least five direct reports.

## Accepted solution
```sql
# Write your MySQL query statement below
select e2.name
from Employee e1
inner join Employee e2
on e1.managerId = e2.id
group by e2.id
having count(e1.id)>=5
```

## Complexity
Query: self-join employee → manager, `GROUP BY` manager, `HAVING COUNT >= 5`.

## Notes
_To add._
