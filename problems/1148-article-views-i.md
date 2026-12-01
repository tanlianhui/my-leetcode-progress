# 1148. Article Views I

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/article-views-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 409 ms | 80.2% | 0B | 100.0% | 2025-10-17 | 10 |
<!-- stats:end -->

## Summary
Authors who viewed at least one of their own articles.

## Accepted solution
```sql
# Write your MySQL query statement below
select distinct author_id as id from Views where author_id = viewer_id order by author_id
```

## Complexity
Query: filter `author_id = viewer_id`, `DISTINCT`, sort.

## Notes
_To add._
