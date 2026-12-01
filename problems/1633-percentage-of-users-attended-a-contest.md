# 1633. Percentage of Users Attended a Contest

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/percentage-of-users-attended-a-contest/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 933 ms | 84.7% | 0B | 100.0% | 2025-10-18 | 1 |
<!-- stats:end -->

## Summary
_To add, in my own words._

## Accepted solution
```sql
# Write your MySQL query statement below
SELECT 
    r.contest_id,
    ROUND(COUNT(DISTINCT r.user_id) * 100.0 / (SELECT COUNT(*) FROM Users), 2) AS percentage
FROM Register r
GROUP BY r.contest_id
ORDER BY percentage DESC, r.contest_id ASC;
```

## Complexity
_To add._

## Notes
_To add._
