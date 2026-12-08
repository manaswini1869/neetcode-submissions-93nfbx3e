# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def same(one, two):
            stack = [(one, two)]
            while stack:
                one, two = stack.pop()
                if not one and not two:
                    continue
                if not one or not two:
                    return False
                if one.val != two.val:
                    return False
                stack.append([one.left, two.left])
                stack.append([one.right, two.right])
            return True

        if not root:
            return False

        if same(root, subRoot):
            return True

        return self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot)
                




