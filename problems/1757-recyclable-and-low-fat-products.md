# 1757. Recyclable and Low Fat Products

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/recyclable-and-low-fat-products/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 470 ms | 90.7% | 0B | 100.0% | 2025-10-17 | 2 |
<!-- stats:end -->

## Summary
Products that are both low-fat and recyclable.

## Accepted solution
```sql
# Write your MySQL query statement below
select product_id from Products where low_fats = "Y" AND recyclable = "Y"
```

## Complexity
Query: two equality filters.

## Notes
_To add._
