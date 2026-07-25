# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        #dfs in order -> check each index of arr to prev
        if root is None:
            return True

        def dfs(node):
            if node.right is None and node.left is None:
                arr.append(node.val)
            elif node.right and node.left:
                dfs(node.left)
                arr.append(node.val)
                dfs(node.right)
            elif node.right is None:
                dfs(node.left)
                arr.append(node.val)
            elif node.left is None:
                arr.append(node.val)
                dfs(node.right)

        arr = []
        dfs(root)
        for i in range(1, len(arr)):
            if arr[i] <= arr[i-1]:
                return False
        return True

        
        