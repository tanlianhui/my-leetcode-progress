# 572. Subtree of Another Tree

**Difficulty:** Easy · **Topics:** Tree, Depth-First Search, String Matching, Binary Tree, Hash Function · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/subtree-of-another-tree/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 39 ms | 85.6% | 19.7 MB | 39.6% | 2026-09-10 | 2 |
<!-- stats:end -->

## Summary
Is one tree a subtree of another?

## Accepted solution
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(root, subRoot):
            if root is None or subRoot is None: 
                if root is None and subRoot is None: 
                    return True
                else:
                    return False
            if root.val != subRoot.val:
                return False
            else:
                return dfs(root.left, subRoot.left) and dfs(root.right, subRoot.right)
                    
        def bfs(root, subRoot):
            if root is None: return False
            if root.val != subRoot.val:
                return bfs(root.left, subRoot) or bfs(root.right, subRoot)
            else: # found match
                return True if dfs(root, subRoot) else bfs(root.left, subRoot) or bfs(root.right, subRoot)
            return False 
    
        return bfs(root, subRoot)
```

## Complexity
For each matching root value, compare whole trees. Time O(m·n) worst case, space O(h) recursion.

## Notes
_To add._
