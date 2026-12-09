# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        def Traversal(root, ans):
            if root is None:
                return
            ans.append(root.val)
            Traversal(root.left, ans)
            Traversal(root.right, ans)

        ans = []
        Traversal(root, ans)
        return ans
        