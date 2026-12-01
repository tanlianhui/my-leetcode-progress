# 2265. Count Nodes Equal to Average of Subtree

**Difficulty:** Medium · **Topics:** Tree, Depth-First Search, Binary Tree · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 51 ms | 75.8% | 19.6 MB | 40.3% | 2026-09-10 | 1 |
<!-- stats:end -->

## Summary
Count nodes whose value equals the (floored) average of their subtree.

## Accepted solution
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        ct = 0
        def dfs(node):
            nonlocal ct

            if node is None:
                return (0, 0)  # base case

            left = dfs(node.left)
            right = dfs(node.right)

            # 用 left 和 right 的結果算出當前節點的答案
            subtree_sum = left[0] + right[0] + node.val
            subtree_cnt = left[1] + right[1] + 1
            # 在這裡判斷並更新 ct
            ct += node.val == subtree_sum // subtree_cnt
            return (subtree_sum, subtree_cnt)
        dfs(root)
        return ct
```

## Complexity
Post-order DFS returning (sum, count). Time O(n), space O(h) recursion.

## Notes
_To add._
