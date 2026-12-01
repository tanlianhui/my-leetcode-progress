# 83. Remove Duplicates from Sorted List

**Difficulty:** Easy · **Topics:** Linked List · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/remove-duplicates-from-sorted-list/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.4 MB | 13.7% | 2026-11-03 | 3 |
<!-- stats:end -->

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

### Attempt 2 (regression: dropped the `else`)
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

`cur` advanced after every removal, so `[1,1,1]` returned `[1,1]`.

## Final solution
```python
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        cur = head
        while cur and cur.next:
            if cur.next and cur.val == cur.next.val:  # change cur.next
                cur.next = cur.next.next
            else:
                cur = cur.next
        return head
```
- After unlinking, `cur` stays put: the new `cur.next` hasn't been compared yet.
- `while cur and cur.next` handles empty and single-node lists, so no early-return guard.
- Polish: `cur.next and` inside the `if` is now redundant.

Tests: `[]`, `[1,1,1]` → `[1]`, `[0,0,1]` → `[0,1]`, `[1,2,2,3,3]` → `[1,2,3]`.

## Complexity
Time O(n), space O(1). No new nodes needed, just a second pointer.

## Notes
- Keep `head` fixed; walk with `cur` ("current").
- Check node existence (`cur.next`), not value truthiness (`cur.val` is falsy for 0).
- Test runs of 3+ duplicates; pairs alone hide the advance bug.
- Common pointer names: `cur`, `prev`, `dummy`, `slow`/`fast`.
