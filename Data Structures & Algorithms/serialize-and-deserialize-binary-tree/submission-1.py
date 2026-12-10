# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        preorder = []
        def dfs(node):
            if not node:
                preorder.append("N")
                return 
            preorder.append(node.val)
            dfs(node.left)
            dfs(node.right)

        dfs(root)

        return ",".join(map(str, preorder))
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        preorder = data.split(",")

        pre_i = 0

        def dfs():
            nonlocal pre_i
            if preorder[pre_i] == "N":
                pre_i += 1
                return None
            
            val = int(preorder[pre_i])
            root = TreeNode(val)
            pre_i += 1
            root.left = dfs()
            root.right = dfs()
            
            return root


        return dfs()

