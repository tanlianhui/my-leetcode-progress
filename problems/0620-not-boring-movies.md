# 620. Not Boring Movies

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/not-boring-movies/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 213 ms | 99.8% | 0B | 100.0% | 2025-10-17 | 3 |
<!-- stats:end -->

## Summary
Odd-id movies whose description isn't "boring", best rating first.

## Accepted solution
```sql
# Write your MySQL query statement below
select *
from cinema
where description not like "%boring%"
and id%2 = 1
order by rating desc
```

## Complexity
Query: filter with `NOT LIKE` and `id % 2 = 1`, `ORDER BY rating DESC`.

## Notes
_To add._
