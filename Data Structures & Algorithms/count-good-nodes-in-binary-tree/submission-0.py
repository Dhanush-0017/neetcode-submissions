# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        maxVal = root.val
        def depthFirstSearch(root, maxVal):
            if root is None:
                return 0
            
            #couting the good nodes
            if root.val >= maxVal:
                count = 1
            else:
                count = 0
            
            #Maximum Value we have seen sofar
            maxVal = max(maxVal, root.val)
            
            count += depthFirstSearch(root.left, maxVal)
            count += depthFirstSearch(root.right, maxVal)
            return count

        return depthFirstSearch(root, root.val)
        