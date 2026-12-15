# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validBST(root, minVal, maxVal):
            if not root:
                return True
            if root.val <= minVal or root.val >= maxVal:
                return False
            leftCheck = validBST(root.left, minVal, root.val)
            rightCheck = validBST(root.right, root.val, maxVal)
            return leftCheck and rightCheck
        return validBST(root, float('-inf'), float('inf'))
        
        