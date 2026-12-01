# 61. Rotate List

**Difficulty:** Medium · **Topics:** Linked List, Two Pointers · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/rotate-list/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 1 ms | 27.4% | 19.4 MB | 19.1% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
Rotate a linked list to the right by `k` places.

## Accepted solution
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head: return None

        # Step 1: traverse to find length and old_tail
        n = 1
        old_tail = head
        while old_tail.next:
            old_tail = old_tail.next
            n += 1

        # Step 2: handle k
        k = k % n
        if k == 0: return head

        # Step 3: find new_tail (node at position n-k-1 from start)
        new_tail = head
        for _ in range(n-k-1):
            new_tail = new_tail.next

        # Step 4: relink
        new_head = new_tail.next # capture it before setting new_tail.next = None
        new_tail.next = None
        old_tail.next = head

        return new_head
```

## Complexity
Find the length and tail, then cut at position `n - k % n`. Time O(n), space O(1).

## Notes
_To add._
