# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        def right(root, level, result):
            if root is None:
                return
            if len(result) == level:
                result.append(root.val)

            right(root.right, level + 1, result)
            right(root.left, level + 1, result)
        
        ans = []
        level = 0
        right(root, level, ans)
        return ans

        