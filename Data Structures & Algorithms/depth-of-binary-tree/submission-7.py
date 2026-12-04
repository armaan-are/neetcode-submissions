# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        count = self.preorder(root, 0)
        return count 
    
    def preorder(self, root, count):
        if root is None:
            return count
        count += 1
        left = self.preorder(root.left, count)
        right = self.preorder(root.right, count)
        return max(left, right)

    