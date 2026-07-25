# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0

        self.count = 1
        def dfs(node, m):
            if node is None:
                return None
            
            if node.val >= m:
                self.count += 1
                m = node.val 

            dfs(node.right, m)
            dfs(node.left, m)

        dfs(root.right, root.val)
        dfs(root.left, root.val)

        return self.count