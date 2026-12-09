# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        idx = {val: i for i, val in enumerate(inorder)}
        pre_i = 0

        def build(lo, hi):
            nonlocal pre_i
            if lo > hi:
                return None
            
            val = preorder[pre_i]
            pre_i += 1
            root = TreeNode(val)

            mid = idx[val]
            root.left = build(lo, mid-1)
            root.right = build(mid+1, hi)

            return root
        return build(0, len(inorder)-1)

        # if not preorder or not inorder:
        #     return None
        # root = TreeNode(preorder[0])
        # mid = inorder.index(preorder[0])

        # root.left = self.buildTree(preorder[1:mid+1], inorder[:mid])
        # root.right = self.buildTree(preorder[mid+1:], inorder[mid+1:])

        # return root


        