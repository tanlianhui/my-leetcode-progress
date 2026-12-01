# 1378. Replace Employee ID With The Unique Identifier

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 1232 ms | 72.9% | 0B | 100.0% | 2025-10-17 | 3 |
<!-- stats:end -->

## Summary
Show each employee's unique ID (or NULL) with their name.

## Accepted solution
```sql
# Write your MySQL query statement below
select euni.unique_id, e.name
from Employees e
left join EmployeeUNI euni
on e.id = euni.id
```

## Complexity
Query: `LEFT JOIN` on `id`.

## Notes
_To add._
