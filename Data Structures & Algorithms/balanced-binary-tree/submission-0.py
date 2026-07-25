# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced = True
        def dfs(node):
            if node is None:
                return 0
            
            right = dfs(node.right)
            left = dfs(node.left)

            if abs(left - right) > 1:
                self.balanced = False
            return 1 + max(right, left)

        dfs(root)
        return self.balanced
        
