# 1251. Average Selling Price

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/average-selling-price/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 868 ms | 71.2% | 0B | 100.0% | 2025-10-18 | 3 |
<!-- stats:end -->

## Summary
Average selling price per product, weighting by units within each price period.

## Accepted solution
```sql
# Write your MySQL query statement below
SELECT 
    p.product_id, 
    IFNULL(ROUND(SUM(price * units) / SUM(units), 2), 0) AS average_price
FROM Prices p
LEFT JOIN UnitsSold u
ON p.product_id = u.product_id
AND p.start_date <= u.purchase_date 
AND u.purchase_date <= p.end_date
GROUP BY p.product_id
```

## Complexity
Query: `LEFT JOIN` on product and date range, `SUM(price·units)/SUM(units)`, `IFNULL` for unsold products.

## Notes
_To add._
