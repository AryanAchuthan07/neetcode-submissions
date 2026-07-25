# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []

        self.h = 0
        self.view = []

        def bfs(queue):
            while queue:
                node = queue[0]
                self.view.append(node.val)

                next_layer = []
                for item in queue:
                    if item.right:
                        next_layer.append(item.right)
                    if item.left:
                        next_layer.append(item.left)
                queue = next_layer
            
        bfs([root])
        return self.view