# 83. Remove Duplicates from Sorted List

**Difficulty:** Easy · **Topics:** Linked List · **Status:** 🟡 Unfinished (regression in latest version)
**Link:** https://leetcode.com/problems/remove-duplicates-from-sorted-list/

## Summary
Given a sorted linked list, delete duplicates so each value appears once.

## My attempts

### Attempt 1
```python
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        while True:
            if head.val and head.next and head.next.val and head.val == head.next.val:
                head.next = head.next.next
                head = head.next
            print(head, "\n-")
        return head
```
Problems: moved `head` itself (lost the start), `while True` never ended, no advance when values differ, `head.val` truthiness fails for value 0, crashed on empty input.

### Latest attempt
```python
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None: return head

        cur = head
        while cur is not None:
            if cur.next and cur.val == cur.next.val:  # change cur.next
                cur.next = cur.next.next
            cur = cur.next
        return head
```

## To do
- `cur` advances after **every** removal. After unlinking, `cur.next` is a new node that hasn't been compared yet. `[1,1,1]` returns `[1,1]`. An earlier version had the right fix: what was it?
- Early-return guard isn't needed; the loop handles empty and single-node lists.

Tests: `[]`, `[1,1,1]` → `[1]`, `[0,0,1]` → `[0,1]`, `[1,2,2,3,3]` → `[1,2,3]`.

## Complexity (once fixed)
Time O(n), space O(1). No new nodes needed, just a second pointer.

## Notes
- Keep `head` fixed; walk with `cur` ("current").
- Check node existence (`cur.next`), not value truthiness (`cur.val` is falsy for 0).
- Test runs of 3+ duplicates; pairs alone hide the advance bug.
- Common pointer names: `cur`, `prev`, `dummy`, `slow`/`fast`.
