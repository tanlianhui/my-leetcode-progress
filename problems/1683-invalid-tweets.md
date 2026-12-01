# 1683. Invalid Tweets

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/invalid-tweets/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 524 ms | 92.7% | 0B | 100.0% | 2025-10-17 | 3 |
<!-- stats:end -->

## Summary
Tweets longer than 15 characters.

## Accepted solution
```sql
select tweet_id from Tweets where length(content) > 15
```

## Complexity
Query: filter on `LENGTH(content) > 15`.

## Notes
_To add._
