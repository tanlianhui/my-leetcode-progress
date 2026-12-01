# 1211. Queries Quality and Percentage

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/queries-quality-and-percentage/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 387 ms | 72.8% | 0B | 100.0% | 2025-10-18 | 1 |
<!-- stats:end -->

## Summary
Per query name: average quality and percentage of poor ratings.

## Accepted solution
```sql
# Write your MySQL query statement below
SELECT 
    query_name,
    ROUND(AVG(rating / position),2) AS quality,
    ROUND(AVG(IF(rating < 3, 1, 0))*100,2) AS poor_query_percentage
FROM Queries q
GROUP BY query_name
```

## Complexity
Query: `GROUP BY query_name` with `AVG` of ratio and of an `IF` flag.

## Notes
_To add._
