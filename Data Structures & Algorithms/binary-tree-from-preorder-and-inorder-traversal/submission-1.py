# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices = {}
        for i, v in enumerate(inorder):
            indices[v] = i
        pre_idx = 0

        def dfs(l, r):
            nonlocal pre_idx
            if l > r:
                return

            root_val = preorder[pre_idx]
            pre_idx += 1

            root = TreeNode(root_val)
            i = indices[root_val]

            root.left = dfs(l, i-1)
            root.right = dfs(i+1, r)
            return root

        return dfs(0, len(inorder) - 1)

        