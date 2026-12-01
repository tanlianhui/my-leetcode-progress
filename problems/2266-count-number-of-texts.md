# 2266. Count Number of Texts

**Difficulty:** Medium · **Topics:** Hash Table, Math, String, Dynamic Programming · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-number-of-texts/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2336 ms | 6.7% | 27.9 MB | 40.6% | 2024-01-18 | 4 |
<!-- stats:end -->

## Summary
Count possible messages from a string of phone keypad presses (mod 1e9+7).

## Accepted solution
```python
class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        import re
        ct = 1
        mod = 1000000007
        groups = re.findall('2+|3+|4+|5+|6+|7+|8+|9+', pressedKeys)
        
        perm3=[1,1,2,4] # three consecutive digits
        perm4=[1,1,2,4] # four 
        while len(perm3)<=100000:
            perm3.append((perm3[-3]+perm3[-2]+perm3[-1])%mod)
            perm4.append((perm4[-4]+perm4[-3]+perm4[-2]+perm4[-1])%mod)
        
        for x in groups:
            if x[0] in '79': # four alphabets
                ct = (ct*perm4[len(x)])%mod
            else:
                ct = (ct*perm3[len(x)])%mod
        return ct
```

## Complexity
Split into runs of the same key; tribonacci-style counts for 3-letter keys, 4-step for 7 and 9. Precomputes tables to 10⁵: time O(N + n), space O(N).

## Notes
_To add._
