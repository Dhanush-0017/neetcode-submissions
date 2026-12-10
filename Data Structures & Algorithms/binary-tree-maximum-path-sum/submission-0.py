# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = float('-inf')
        def depthFirstSearch(root):
            nonlocal result
            if root is None:
                return
            left_node = self.maxHeight(root.left)
            right_node = self.maxHeight(root.right)
            current_node = root.val
            result = max(result, left_node + right_node + current_node)
            depthFirstSearch(root.left)
            depthFirstSearch(root.right)
        depthFirstSearch(root)
        return result


    def maxHeight(self, root):
        if root is None:
            return 0
        left_max = self.maxHeight(root.left)
        right_max = self.maxHeight(root.right)
        current = root.val
        total = current + left_max + right_max
        return max(0, total)
        