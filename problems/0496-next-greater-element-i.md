# 496. Next Greater Element I

**Difficulty:** Easy · **Topics:** Monotonic Stack, Hash Table · **Status:** ✅ Solved (brute force) · 🟡 monotonic stack unfinished
**Link:** https://leetcode.com/problems/next-greater-element-i/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 25 ms | 12.7% | 19.3 MB | 73.0% | 2026-11-09 | 1 |
<!-- stats:end -->

## Summary
For each value in `nums1`, find the first greater value to its right in `nums2`, or -1.

## Solution 1: brute force, O(n·m)
```python
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        for idx, i in enumerate(nums1):
            for j in nums2[nums2.index(i)+1:]:
                if i < j:
                    res.append(j)
                    break
            if len(res) < idx+1:
                res.append(-1)
        return res
```
Polish: `for ... else` replaces the length check (`else` runs only if the loop didn't `break`).

## Latest attempt: monotonic stack
```python
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        next_greater = {}
        stack = []
        for num in nums2:
            while stack and < num:
                next_greater[num] = stack
            stack.append(num)
        return [next_greater[x] if x in next_greater else -1 for x in nums1]
```

## To do
- **Top** of the stack is `stack[-1]` (peek) or `stack.pop()` (remove and return).
- The dict line is backwards: the key is the element that got **answered** (the popped top), the value is its answer (`num`).
- Nothing removes the top, so the `while` never ends.
- Return line is fine; `next_greater.get(x, -1)` is shorter.

Check: `nums2 = [1,3,4,2]` should build `{1: 3, 3: 4}`; `nums1 = [4,1,2]` → `[-1,3,-1]`.

## Notes
- The stack holds elements still waiting for something greater; it's always decreasing from bottom to top.
- Each element is pushed once and popped at most once, so O(n + m) despite the nested `while`.
- Same pattern: LC739, LC503, LC84.
