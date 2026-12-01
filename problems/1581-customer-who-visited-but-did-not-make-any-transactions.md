# 1581. Customer Who Visited but Did Not Make Any Transactions

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 1146 ms | 94.9% | 0B | 100.0% | 2025-10-17 | 10 |
<!-- stats:end -->

## Summary
Customers with visits that had no transaction, and how many.

## Accepted solution
```sql
# Write your MySQL query statement below
SELECT customer_id, COUNT(v.visit_id) AS count_no_trans
FROM Visits v
LEFT JOIN Transactions t
    ON v.visit_id = t.visit_id
WHERE t.transaction_id IS NULL
GROUP BY customer_id
```

## Complexity
Query: `LEFT JOIN` transactions, keep `NULL`s, `GROUP BY customer_id`.

## Notes
_To add._
