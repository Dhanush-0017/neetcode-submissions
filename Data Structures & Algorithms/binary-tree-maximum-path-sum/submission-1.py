# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = root.val

        def depthFirstSearch(root):
            nonlocal result
            if root is None:
                return 0
            
            #left_root
            left = depthFirstSearch(root.left)
            left = max(0, left)

            #right_root
            right = depthFirstSearch(root.right)
            right = max(0, right)

            #calcuation the max so far
            current_length = left + root.val + right
            result = max(result, current_length)

            return max(left, right) + root.val

        depthFirstSearch(root)
        return result


