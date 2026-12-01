# 2058. Find the Minimum and Maximum Number of Nodes Between Critical Points

**Difficulty:** Medium · **Topics:** Linked List · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/find-the-minimum-and-maximum-number-of-nodes-between-critical-points/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 79 ms | 60.5% | 63 MB | 75.1% | 2026-09-01 | 2 |
<!-- stats:end -->

## Summary
Min and max distance between critical points (local minima/maxima) in a linked list.

## Accepted solution
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        prev_val = 0
        id = []
        ct = 0
        while head:
            if head.next and prev_val != 0:
                if (prev_val > head.val and head.val < head.next.val) or (prev_val < head.val and head.val > head.next.val):
                    id.append(ct)
            ct += 1
            prev_val = head.val
            head = head.next
        if len(id) > 1:
            max_distance = id[-1] - id[0]
            min_distance = min([id[i+1] - id[i] for i in range(len(id) - 1)])
        else:
            min_distance, max_distance = -1, -1
        return [min_distance, max_distance]
```

## Complexity
One pass recording critical indices. Time O(n), space O(c) for c critical points.

## Notes
_To add._
