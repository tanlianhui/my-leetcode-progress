# 2130. Maximum Twin Sum of a Linked List

**Difficulty:** Medium · **Topics:** Linked List, Two Pointers, Stack · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 74 ms | 32.8% | 62.9 MB | 27.7% | 2026-06-15 | 1 |
<!-- stats:end -->

## Summary
Maximum twin sum (i-th node + i-th from the end) in an even-length list.

## Accepted solution
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        ls = []
        while True:
            if head == None:
                break
            ls.append(head.val)
            head = head.next

        maximum = 0
        for i in range(len(ls)//2):
            maximum = max(ls[i] + ls[len(ls)-1-i], maximum)
        return maximum
```

## Complexity
Copy values into a list, pair from both ends. Time O(n), space O(n).

## Notes
_To add._
