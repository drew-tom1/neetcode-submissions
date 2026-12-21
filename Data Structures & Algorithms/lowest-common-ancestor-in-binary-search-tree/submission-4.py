# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# when both are on the same side of the tree, dfs
# if they are on different subtrees, then we return current node as LCA?

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root or not p or not q:
            return None

        def dfs(node):
            if max(p.val, q.val) < node.val:
                return dfs(node.left)
            elif min(p.val, q.val) > node.val:
                return dfs(node.right)
            else:
                return node

        return dfs(root)
        