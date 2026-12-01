# 2196. Create Binary Tree From Descriptions

**Difficulty:** Medium · **Topics:** Array, Hash Table, Tree, Binary Tree · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/create-binary-tree-from-descriptions/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 129 ms | 79.3% | 27.8 MB | 30.0% | 2026-06-08 | 2 |
<!-- stats:end -->

## Summary
Build a binary tree from (parent, child, isLeft) triples and return the root.

## Accepted solution
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional[TreeNode]:
        d = dict()
        root = dict()

        for parent, child, isLeft in descriptions:
            if parent not in d:
                d[parent] = TreeNode(parent)
            if child not in d:
                d[child] = TreeNode(child)
            if isLeft == 1:
                d[parent].left = d[child]
            else:
                d[parent].right = d[child]

            if root.get(parent, 0) != -1:
                root[parent] = 1

            root[child] = -1

        root_val = 0
        for node, state in root.items():
            if state == 1:
                root_val = node
                break

        return d[root_val]
```

## Complexity
Node map plus "has a parent" flags. Time O(n), space O(n).

## Notes
_To add._
