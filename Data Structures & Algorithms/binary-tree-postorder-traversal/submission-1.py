# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recursive_postorder(self, root, arr):
        if root is None:
            return
        
        self.recursive_postorder(root.left, arr)
        self.recursive_postorder(root.right, arr)
        arr.append(root.data)
    

    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        arr = []
        self.recursive_postorder(root, arr)
        return arr
        
        