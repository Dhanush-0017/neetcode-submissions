# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recursiveInorder(self, root, arr):
        if root is None:
            return 
        
        self.recursiveInorder(root.left, arr)
        arr.append(root.val)
        self.recursiveInorder(root.right, arr)


    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        arr = []
        self.recursiveInorder(root, arr)
        return arr
        