# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        sol = [[root.val]]
        children = self.findChildren([root])
        while children:
            add = []
            for child in children:
                add.append(child.val)
            sol.append(add)
            children = self.findChildren(children)

        return sol

    def findChildren(self, arr):
            level = []
            for child in arr:
                if child.left:
                    level.append(child.left)
                if child.right:
                    level.append(child.right)
            
            return level