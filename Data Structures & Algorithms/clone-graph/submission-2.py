"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        
        visited = {}

        root = Node(node.val, [])
        queue = deque([(node, root)])

        visited[node.val] = root

        while queue:
            cur, copy = queue.popleft()

            for nbr in cur.neighbors:
                if nbr.val not in visited:
                    copyNbr = Node(nbr.val, [])
                    queue.append((nbr, copyNbr))
                    visited[nbr.val] = copyNbr

                copy.neighbors.append(visited[nbr.val])
            
        return root

                


