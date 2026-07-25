# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        i = 0
        sol = []
        def dfs(node):
            if sol:
                return
            if node.left:
                dfs(node.left)
            nonlocal i
            i += 1
            if i == k:
                sol.append(node.val)
            if node.right:
                dfs(node.right)
        
        dfs(root)
        return sol[0]