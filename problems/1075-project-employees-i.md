# 1075. Project Employees I

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/project-employees-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 456 ms | 93.2% | 0B | 100.0% | 2025-10-18 | 1 |
<!-- stats:end -->

## Summary
Average experience (2 decimals) of employees per project.

## Accepted solution
```sql
# Write your MySQL query statement below
SELECT project_id, ROUND(AVG(experience_years), 2) AS average_years
FROM Project p
LEFT JOIN Employee e
ON p.employee_id = e.employee_id
GROUP BY p.project_id
```

## Complexity
Query: join, `GROUP BY project_id`, `ROUND(AVG(...), 2)`.

## Notes
_To add._
