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
        queue = deque([root])
        visited = set()
        output = []
        while queue:
            level = []
            level_size = len(queue)
            for i in range(level_size):
                node = queue.popleft()
                if node.left:
                    if node.left not in visited:
                        visited.add(node.left)
                        queue.append(node.left)
                if node.right:
                    if node.right not in visited:
                        visited.add(node.right)
                        queue.append(node.right)
                level.append(node.val)
            output.append(level)
        return output