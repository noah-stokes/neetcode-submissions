# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root == None:
            return "$"

        res = ""

        queue = deque([root])

        while queue:
            curr = queue.popleft()

            if curr == None:
                res += "$"
            else:
                res += str(curr.val) + "$"
                queue.append(curr.left)
                queue.append(curr.right)
        
        return res
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        n = len(data)

        if data == "$":
            return None
        
        tree = []
        i = 0
        while data:
            j = data.find("$")
            d = data[i:j]

            if d == "":
                tree.append(None)
            else: 
                tree.append(int(d))

            data = data[j+1:n]
        
        root = TreeNode(tree[0])
        queue = deque([root])
        i = 1

        while queue:
            curr = queue.popleft()

            if tree[i] is not None:
                curr.left = TreeNode(tree[i])
                queue.append(curr.left)
            i += 1

            if tree[i] is not None:
                curr.right = TreeNode(tree[i])
                queue.append(curr.right)
            i += 1

        return root

                
            


