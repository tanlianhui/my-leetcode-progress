# 1068. Product Sales Analysis I

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/product-sales-analysis-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 1656 ms | 18.6% | 0B | 100.0% | 2025-10-17 | 2 |
<!-- stats:end -->

## Summary
Product name, year and price for each sale.

## Accepted solution
```sql
# Write your MySQL query statement below
select p.product_name, s.year, s.price 
from Sales s
left join Product p
on s.product_id = p.product_id
```

## Complexity
Query: join Sales to Product on `product_id`.

## Notes
_To add._
