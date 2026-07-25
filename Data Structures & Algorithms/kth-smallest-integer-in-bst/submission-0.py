# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def traverse(root):
            if root.right:
                heap.append(root.right.val)
                traverse(root.right)
            if root.left:
                heap.append(root.left.val)
                traverse(root.left)

        heap = [root.val]
        traverse(root)
        heapq.heapify(heap)

        x = 0
        for i in range(k):
            x = heapq.heappop(heap)

        return x
            