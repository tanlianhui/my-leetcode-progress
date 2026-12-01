# 2095. Delete the Middle Node of a Linked List

**Difficulty:** Medium · **Topics:** Linked List, Two Pointers · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 91 ms | 68.6% | 62.3 MB | 70.5% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
Delete the middle node of a linked list.

## Accepted solution
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head.next == None: return None

        fast = head
        slow = head
        while fast:
            fast = fast.next.next
            if fast and fast.next:
                slow = slow.next
            else:
                break
        
        if slow.next and slow.next.next:
            slow.next = slow.next.next
        else:
            slow.next = None
        return head
```

## Complexity
Fast/slow pointers. Time O(n), space O(1).

## Notes
_To add._
