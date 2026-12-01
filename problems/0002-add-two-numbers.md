# 2. Add Two Numbers

**Difficulty:** Medium · **Topics:** Linked List, Math, Recursion · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/add-two-numbers/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 94 ms | 5.7% | 13.9 MB | 100.0% | 2022-04-11 | 1 |
<!-- stats:end -->

## Summary
Two numbers are stored as linked lists of digits in reverse order; return their sum in the same form.

## Accepted solution
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:  # referring to badrabbit's code
        result = ListNode(0)
        result_tail = result
        carry = 0
                
        while l1 or l2 or carry:            
            val1  = (l1.val if l1 else 0)
            val2  = (l2.val if l2 else 0)
            carry, out = divmod(val1 + val2 + carry, 10)  # return the quotient and remainder
                      
            result_tail.next = ListNode(out)
            result_tail = result_tail.next          
            
            l1 = (l1.next if l1 else None)
            l2 = (l2.next if l2 else None)
               
        return result.next
```

## Complexity
Time O(max(m, n)), space O(max(m, n)) for the result list (O(1) extra).

## Notes
_To add._
