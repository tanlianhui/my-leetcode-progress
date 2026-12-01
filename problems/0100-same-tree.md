# 100. Same Tree

**Difficulty:** Easy · **Topics:** Tree, Depth-First Search, Breadth-First Search, Binary Tree · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/same-tree/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.3 MB | 42.8% | 2026-06-16 | 2 |
<!-- stats:end -->

## Summary
Are two binary trees identical in shape and values?

## Accepted solution
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p == None and q == None: return True
        if p == None or q == None: return False
        if p.val != q.val: return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right) # recursion both left and right simultaneously
```

## Complexity
Recursive DFS. Time O(n), space O(h) recursion, h = tree height.

## Notes
_To add._
