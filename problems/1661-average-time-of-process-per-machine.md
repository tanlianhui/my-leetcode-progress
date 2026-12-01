# 1661. Average Time of Process per Machine

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/average-time-of-process-per-machine/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 247 ms | 75.9% | 0B | 100.0% | 2025-10-17 | 8 |
<!-- stats:end -->

## Summary
Average processing time per machine.

## Accepted solution
```sql
# Write your MySQL query statement below
SELECT 
    s.machine_id, 
    ROUND(AVG(e.timestamp-s.timestamp),3) as processing_time 
FROM Activity s
JOIN Activity e 
ON e.machine_id=s.machine_id
WHERE s.activity_type='start' AND e.activity_type='end'
GROUP BY s.machine_id
```

## Complexity
Query: self-join start and end rows on machine (and process), `AVG(end − start)`.

## Notes
_To add._
