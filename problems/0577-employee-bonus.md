# 577. Employee Bonus

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/employee-bonus/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 1026 ms | 70.0% | 0B | 100.0% | 2025-10-17 | 1 |
<!-- stats:end -->

## Summary
Employees with a bonus under 1000 or no bonus.

## Accepted solution
```sql
# Write your MySQL query statement below
select e.name, b.bonus 
from Employee e
left join Bonus b
on e.empId = b.empId
where b.bonus < 1000 or b.bonus is null
```

## Complexity
Query: `LEFT JOIN` bonus, filter `< 1000 OR IS NULL`.

## Notes
_To add._
