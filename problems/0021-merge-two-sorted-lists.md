# 21. Merge Two Sorted Lists

**Difficulty:** Easy · **Topics:** Linked List, Recursion · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/merge-two-sorted-lists/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 2 ms | 8.6% | 19.3 MB | 43.7% | 2026-06-16 | 1 |
<!-- stats:end -->

## Summary
Merge two sorted linked lists into one sorted list.

## Accepted solution
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        current = res

        if list1 == None: return list2
        if list2 == None: return list1
        
        while list1 and list2:
            if list1.val < list2.val:
                current.next = list1
                current = current.next
                list1 = list1.next
            elif list1.val >= list2.val:
                current.next = list2
                current = current.next
                list2 = list2.next

        current.next = list1 if list1 else list2 # while loop breaks once either list1 or list2 is empty

        return res.next
```

## Complexity
Time O(m + n), space O(1): relinks the existing nodes.

## Notes
_To add._
