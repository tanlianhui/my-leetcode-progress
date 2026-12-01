# 2126. Destroying Asteroids

**Difficulty:** Medium · **Topics:** Array, Greedy, Sorting · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/destroying-asteroids/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 81 ms | 31.7% | 34 MB | 23.8% | 2026-06-04 | 1 |
<!-- stats:end -->

## Summary
Can a planet absorb every asteroid if it grows with each one it beats?

## Accepted solution
```python
class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: List[int]) -> bool:
        asteroids.sort()
        for ast in asteroids:
            if mass >= ast:
                mass += ast
            else:
                return False
        return True
```

## Complexity
Greedy: sort, absorb smallest first. Time O(n log n), space O(n) worst case for the sort.

## Notes
_To add._
