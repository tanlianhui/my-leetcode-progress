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
_To add, in my own words._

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
_To add._

## Notes
_To add._
