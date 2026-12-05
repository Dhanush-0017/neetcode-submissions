# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recursivePreorder(self, root, arr):
        if root is None:
            return
        arr.append(root.val)
        self.recursivePreorder(root.left, arr)
        self.recursivePreorder(root.right, arr)

    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        self.recursivePreorder(root, ans)
        return ans
        