# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0

        if not root.left and not root.right:
            return 0
        
        self.maxD = -1

        def cal(node):
            if not node:
                return 0
            lh = cal(node.left)
            rh = cal(node.right)

            self.maxD = max(self.maxD, lh+rh)

            return 1 + max(lh, rh)
        cal(root)
        return self.maxD

        